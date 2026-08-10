"""
===========================================================
Detector V2.3
Event-Based AI Motion Detection
===========================================================
"""

import os

os.environ["TORCH_CPP_LOG_LEVEL"] = "ERROR"
os.environ["PYTORCH_ENABLE_NNPACK"] = "0"

import time
import cv2

import config

from ffmpeg_reader import FFmpegReader,FFmpegConnected,FFmpegClear 
from yolo_engine import YOLOEngine
from snapshot import Snapshot
from notifier import send_email
from telegramnotifier import send_telegram_alert
import blynknotifier
from notifications import notify

from blynkcommands import command_queue
from enums import CommandType, NotifyTarget
import queue


        
if config.BLYNK_ENABLED:
    blynknotifier.start_blynk()


def run():

    print("Starting Detector V2.3")

    reader = FFmpegReader()
    reader.start()

    yolo = YOLOEngine()

    snapshot = Snapshot()

    print(
        f"Detection interval = {config.DETECTION_INTERVAL:.1f} seconds"
    )


    # -------------------------------------------------------
    # Event Notification State
    # -------------------------------------------------------

    person_present      = False
    
    time.sleep(config.DETECTION_INTERVAL)
    
    now = time.time()

    last_person_seen    = 0
    
    begin_person_seen   = 0
    
    live_no_person      = now

    FFmpegTimer         = now
    
    FFmpegDamaged         = now
    
    CLEAR_DELAY         = 900       # seconds with no person before rearming
    PRESENCE_DELAY      = 1800      # seconds with  person still present rearming
    LIVE_DELAY          = 36000     # seconds with  no person detected for 10 hours
    FFmpeg_Disconnected_DELAY = 3600  # Camera disconnected delay 1 Hour
    
    detected_object     = ""
    if config.BLYNK_ENABLED:
        blynknotifier.terminal_clear()
        print("Starting the NVR...")
    
    while True:
        FFmpegelapsed           = now - FFmpegTimer
        FFmpegDamagedelapsed    = now - FFmpegTimer
        if FFmpegConnected == True:
             FFmpegTimer = now
        
        elif FFmpegelapsed >= FFmpeg_Disconnected_DELAY and FFmpegConnected == False:

            print("=" * 60)
            print("FFmpeg Disconnected  ")
            print("Check Camera")
            print("=" * 60)   
            notify( [NotifyTarget.BLYNK],subject="Check Camera",message="FFmpeg Disconnected, power on the camera",image_path=None)
            FFmpegTimer = now

        if FFmpegClear == True:
             FFmpegDamaged = now
        elif FFmpegDamagedelapsed >= FFmpeg_Disconnected_DELAY and FFmpegClear == False:

            print("=" * 60)
            print("FFmpeg Connected  ")
            print("Camera damaged")
            print("=" * 60)   
            notify( [NotifyTarget.BLYNK],subject="Check Camera",message="FFmpeg Connected, Camera on but damaged or obscured",image_path=None)
            FFmpegDamaged = now
                                
    # -------------------------------------------------------
    # Frame processing
    # -------------------------------------------------------                 
        time.sleep(config.DETECTION_INTERVAL)

        frame = reader.get_frame()

  #      if frame is None:
  #          continue


        detections = yolo.detect(frame)

        person_found = False


        for det in detections:
            
            if FFmpegConnected and FFmpegClear:
                detected_object = det["class"]

                if det["class"] == "person":
                    print(
                    f"Detected a {det['class']} with {det['confidence']:.2%} confidence"
                    )

                else:
                    print("Detected a ", det["class"])


    #            if det["class"] != "person":
    #                continue

                if det["class"] == "person" :
                    person_found = True
                else:
                    person_found = False

                x1, y1, x2, y2 = det["bbox"]

                confidence = det["confidence"]


                cv2.rectangle(
                    frame,
                    (x1, y1),
                    (x2, y2),
                    (0, 255, 0),
                    2
                )


                cv2.putText(
                    frame,
                    f"Person {confidence:.2f}",
                    (x1, max(20, y1 - 8)),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.6,
                    (0, 255, 0),
                    2
                )

            else:
                    person_found = False   


        # ------------------------------------------------
        # Event State Machine
        # ------------------------------------------------

        now = time.time()


        if person_found:

            last_person_seen    = now   #reset
            live_no_person      = now   #reset
                    
            if not person_present:

                print("=" * 60)
                print("NEW PERSON EVENT")
                print(time.strftime("%Y-%m-%d %H:%M"))
                print("=" * 60)

                if FFmpegConnected == True:
                    image_path = snapshot.save(frame)
                else:
                    image_path = None 
                    
                msg =config.DETECTOR_NAME + " detected " + detected_object
                notify(
                    NotifyTarget.ALL,
                    subject="Motion detected",
                    message=msg,
                    image_path=image_path,
                )


                begin_person_seen = now
                # Lock notification until scene is clear
                person_present = True


            else:

                # Same event, do nothing
                print("Last detected person still present")
                presence_elapsed = now - begin_person_seen

                print(
                    f"Same person still present "
                    f"({presence_elapsed:.1f}s since last detection)"
                    )

                if presence_elapsed >= PRESENCE_DELAY:

                    print("=" * 60)
                    print("Preson still present")
                    print("Detector rearmed")
                    print("=" * 60)
                    person_present = False


        else:

                    # Nobody detected

                    if person_present:

                        elapsed = now - last_person_seen

                        print(
                            f"Same person detected "
                            f"({elapsed:.1f}s since last detection, restarting clear timer..)"
                        )


                        if elapsed >= CLEAR_DELAY:

                            print("=" * 60)
                            print("Scene clear")
                            print("Detector rearmed")
                            print("=" * 60)
                            

                            person_present = False

                    else:
                        # Nobody detected
                        # no person present 

                        live_elapsed = now - live_no_person
                        
                        if FFmpegConnected and FFmpegClear:
                            print(
                                f"No person detected "
                                f"({live_elapsed:.1f}s since last detection to send live message..)"
                            )
                        else:
                            live_no_person = now

                        if live_elapsed >= LIVE_DELAY and FFmpegConnected and FFmpegClear :

                            print("=" * 60)
                            print("No person detected")
                            print("sending Live message")
                            print("=" * 60)

                            live_no_person      = now
                            begin_person_seen   = now
                            last_person_seen    = now
                            person_present      = False
                            person_found        = False

                            msg = f"{config.DETECTOR_NAME} - Live - {detected_object}"

                            notify(NotifyTarget.BLYNK,subject="Live Status",message=msg,image_path=None,)

                            print(msg)
                    
         
   # -------------------------------------------------------
    # Blynk queue State
    # -------------------------------------------------------       


        try:
            cmd = command_queue.get_nowait()
            
            if cmd.command is CommandType.RECORD:
                if cmd.value:
                    print("Enable recording")
                else:
                    print("Disable recording")
                live_no_person = now     

            elif cmd.command is CommandType.SNAPSHOT:
                if cmd.value :
                    print("Sending a snapshot")

                    if FFmpegConnected == True:
                        image_path = snapshot.save(frame)
                    else:
                        image_path = None 
                        
                    msg = f"{config.DETECTOR_NAME} manual snapshot"
                    msg =config.DETECTOR_NAME  #+ " detected " + detected_object
                    notify( [NotifyTarget.TELEGRAM, NotifyTarget.BLYNK],subject="Snapshot",message=msg,image_path=image_path,)
                live_no_person = now    

            elif cmd.command is CommandType.REBOOT:
                if cmd.value:
                    print("Reboot the NVR")
                    live_no_person = now 
            elif cmd.command is CommandType.CLEAR:
                if cmd.value:
                    print("Terminal clear")        
                    blynknotifier.terminal_clear()
                    live_no_person = now 

        except queue.Empty:
            pass
            
         
    reader.stop()



if __name__ == "__main__":

    run()
