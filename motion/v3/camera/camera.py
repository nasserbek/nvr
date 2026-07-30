from v3.camera.ffmpeg_reader import FFmpegReader
from v3.core.component import Component
from v3.camera.frame_health import FrameHealthChecker
from v3.camera.camera_state import CameraState


class Camera(Component):
    """
    Camera subsystem.

    Owns the FFmpegReader and provides frames to the application.
    """

    def __init__(self, state):

        super().__init__(state)

        self.reader = None
        self.frame = None

        self.health = FrameHealthChecker()
        self.last_state = None

        self.state.camera_state = CameraState.OFFLINE

        print("Camera created")

    def start(self):

        super().start()

        print("Starting camera")

        self.reader = FFmpegReader()
        self.reader.start()

    def update(self):

        if self.reader is None:
            return

        frame = self.reader.get_frame()

        self.frame = frame
        self.state.frame = frame

        state = self.health.check(frame)

        if state != self.last_state:

            print(f"Camera state -> {state.name}")

            self.last_state = state

        self.state.camera_state = state

        if frame is None:
            return

        print("Frame received")

    def stop(self):

        if self.reader is not None:

            self.reader.stop()
            self.reader = None

        super().stop()

        print("Camera stopped")
