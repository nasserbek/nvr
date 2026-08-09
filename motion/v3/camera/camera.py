from v3.camera.ffmpeg_reader import FFmpegReader
from v3.core.component import Component
from v3.camera.frame_health import FrameHealthChecker
from v3.camera.camera_state import CameraState
from v3.core.component import Component, ComponentPriority
from v3.camera.events import CameraStateChanged
from v3.camera.events import (

    CameraStateChanged,

    FrameReady,

)
from datetime import datetime


class Camera(Component):
    """
    Camera subsystem.

    Owns the FFmpegReader and provides frames to the application.
    """
    priority = ComponentPriority.CAMERA

    def __init__(self, state):

        super().__init__(state)

        #
        # Camera configuration
        #

        self.name = "Front Door"

        self.stream_name = "camera1"

        self.camera_rtsp_url = "rtsp://100.108.227.105:8554/av0_0"

        self.stream_name = "camera1"

        self.ai_width = 640

        self.ai_height = 360

        self.ai_fps = 5


        self.reader = None
        self.frame = None

        self.health = FrameHealthChecker()
        self.last_state = None

        self.state.camera_state = CameraState.OFFLINE

        print("Camera created")

    @property
    def mediamtx_url(self):

        return (

            f"rtsp://127.0.0.1:8554/"

            f"{self.stream_name}"

        )

    def start(self):

        super().start()

        print("Starting camera")

        self.reader = FFmpegReader(

            self,

        )
        self.reader.start()

    def update(self):

        if self.reader is None:
            return


        frame = self.reader.get_frame()

        if frame is None:
            return
        self.frame = frame
        self.state.frame = frame

        self.state.events.publish(

            FrameReady(

                timestamp=datetime.now(),

                source="Camera",

                frame=frame,

            )
        )

        state = self.health.check(frame)

        if state != self.last_state:

           match state:

               case CameraState.OFFLINE:

                   print("Camera offline")
                   self.state.events.publish(
                       CameraStateChanged(
                           timestamp=datetime.now(),
                           source="Camera",
                           previous=self.last_state,
                           current=state,
                       )
                    )



               case CameraState.ONLINE:
                   print("Camera online")

               case CameraState.DAMAGED:
                   print("Camera damaged")

       #     print(f"Camera state -> {state.name}")

           self.last_state = state

        self.state.camera_state = state

        if frame is None:
            return

       # print("Frame received")

    def stop(self):

        if self.reader is not None:

            self.reader.stop()
            self.reader = None

        super().stop()

        print("Camera stopped")

    def get_status(self):

        return {

            "name": self.name,

            "state": self.state.camera_state.name,

            "stream": self.stream_name,

            "reader": self.reader is not None,

        }
