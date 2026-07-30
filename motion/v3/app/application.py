import time

from v3.core.state import AppState

from v3.app.builder import ApplicationBuilder

from v3.camera.camera import Camera
from v3.detection.detector import Detector
from v3.recording.recorder import Recorder
from v3.notifications.manager import NotificationManager


class Application:

    def __init__(self):

        print("Creating Application...")

        self.state = AppState()

        #
        # Build all application components
        #
        builder = ApplicationBuilder(self.state)

        self.components = builder.build()

        #
        # Temporary typed references
        # (will disappear later)
        #
        self.camera = next(
            c for c in self.components if isinstance(c, Camera)
        )

        self.detector = next(
            c for c in self.components if isinstance(c, Detector)
        )

        self.recorder = next(
            c for c in self.components if isinstance(c, Recorder)
        )

        self.notifications = next(
            c for c in self.components if isinstance(c, NotificationManager)
        )

        #
        # Print execution order
        #
        print("\n=== Execution Order ===")

        for component in self.components:

            print(f"{component.priority:3}  {component.__class__.__name__}")

        print()

        #
        # Print initial status
        #
        self.print_status()

    def print_status(self):

        print("\n=== Component Status ===")

        for component in self.components:

            print(
                f"{component.__class__.__name__:20} "
                f"{component.status.name}"
            )

        print()

    def run(self):

        print("Starting Application...")

        try:

            #
            # Start all components
            #
            for component in self.components:

                component.start()

            #
            # Main loop
            #
            while self.state.running:

                for component in self.components:

                    component.update()

                time.sleep(0.001)

        except KeyboardInterrupt:

            print("\nStopping application...")

        finally:

            #
            # Stop components in reverse order
            #
            for component in reversed(self.components):

                component.stop()

            print("Application stopped.")
