from v3.core.state import AppState

from v3.camera.camera import Camera
from v3.detection.detector import Detector
from v3.recording.recorder import Recorder
from v3.notifications.manager import NotificationManager


class Application:

    def __init__(self):

        print("Creating Application...")

        self.state = AppState()

        self.camera = Camera(self.state)
        self.detector = Detector(self.state)
        self.recorder = Recorder(self.state)
        self.notifications = NotificationManager(self.state)

    def run(self):

        print("Starting Application...")
