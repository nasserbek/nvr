import threading
import time
import logging

import blynklib
import config

from enums import CommandType, NotifyTarget


from blynkcommands import command_queue, Command
from enums import CommandType, NotifyTarget



blynk = blynklib.Blynk(
    config.BLYNK_TOKEN,
    server=config.BLYNK_SERVER,
    port=8080
)

terminal_buffer = ""


def _blynk_loop():
    while True:
        try:
            blynk.run()
        except Exception as e:
            logging.error(f"Blynk error: {e}")

        time.sleep(0.01)


def start_blynk():
    thread = threading.Thread(
        target=_blynk_loop,
        daemon=True
    )
    thread.start()

    # Give it a moment to connect
    time.sleep(2)


def terminal_clear():
    try:
        blynk.virtual_write(102, "clr")
    except Exception as e:
        logging.error(f"Failed to clear Blynk terminal: {e}")

def terminal_print(message):
    try:
        blynk.virtual_write(102, message)
    except Exception as e:
        logging.error(f"Failed to send message: {e}")   
    
    
def send_terminal_alert(camera_name, message):
    global terminal_buffer

    now = time.strftime("%Y-%m-%d %H:%M")

    terminal_buffer += (
        f"\n🚨 {now} - {message}: {camera_name}"
    )

    terminal_buffer = "\n".join(
        terminal_buffer.split("\n")[-20:]
    )

    try:
        terminal_print(terminal_buffer)
        # Flush terminal buffer
        terminal_buffer = ""
        logging.info("Blynk notification sent")

    except Exception as e:
        logging.error(f"Failed to send Blynk message: {e}")



def send_terminal_test(camera_name, message):

    print(">>> send_terminal_alert START")
    
    now = time.strftime("%Y-%m-%d %H:%M:%S")

    text = f"\n🚨 {now} - {message}: {camera_name}"

    print("Sending Blynk text:", text)

    blynk.virtual_write(102, text)

    print(">>> send_terminal_alert END")



@blynk.handle_event("write V10")
def button_handler(pin, value):
    command_queue.put(
        Command(CommandType.RECORD, value[0] == "1")
    )


@blynk.handle_event("write V11")
def snapshot_handler(pin, value):
    if value[0] != "1":
        return    
    command_queue.put(
        Command(CommandType.SNAPSHOT, True)
    )


@blynk.handle_event("write V12")
def button_handler(pin, value):
    if value[0] != "1":
        return
    command_queue.put(
            Command(CommandType.REBOOT , value[0] == "1")
        )
    
@blynk.handle_event("write V13")
def button_handler(pin, value):
    if value[0] != "1":
        return
    command_queue.put(
            Command(CommandType.CLEAR , value[0] == "1")
        )   