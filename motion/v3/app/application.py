import time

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

        self.components = [
            self.camera,
            self.detector,
            self.recorder,
            self.notifications,
        ]

        self.print_status()

    def print_status(self):

        print("\n=== Component Status ===")

        for component in self.components:
            print(f"{component.__class__.__name__:20} {component.status.name}")

        print()

    def run(self):

        print("Starting Application...")

        try:

            # Start all components
            for component in self.components:
                component.start()

            while self.state.running:

                # Update all components
                for component in self.components:
                    component.update()

                # Prevent busy waiting
                time.sleep(0.001)

        except KeyboardInterrupt:

            print("\nStopping application...")

        finally:

            # Stop components in reverse order
            for component in reversed(self.components):
                component.stop()

            print("Application stopped.")
