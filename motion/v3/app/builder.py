from v3.camera.camera import Camera
from v3.detection.detector import Detector
from v3.session.manager import DetectionSessionManager
from v3.notifications.manager import NotificationManager
from v3.recorder.recorder import Recorder


class ApplicationBuilder:

    def __init__(self, state):

        self.state = state

    def build(self):

        camera = Camera(self.state)

        detector = Detector(self.state)

        session = DetectionSessionManager(self.state)

        recorder = Recorder(self.state)

        notifications = NotificationManager(self.state)

        components = [

            camera,

            detector,

            session,

            recorder,

            notifications,

        ]

        components.sort(key=lambda c: c.priority)

        return components