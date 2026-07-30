from v3.camera.camera import Camera
from v3.detection.detector import Detector
from v3.recording.recorder import Recorder
from v3.notifications.manager import NotificationManager


class ApplicationBuilder:

    def __init__(self, state):

        self.state = state

    def build(self):

        components = [

            Camera(self.state),
            Detector(self.state),
            Recorder(self.state),
            NotificationManager(self.state),

        ]

        components.sort(key=lambda c: c.priority)

        return components
