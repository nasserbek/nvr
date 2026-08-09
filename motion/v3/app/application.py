import time

from v3.core.state import AppState

from v3.app.builder import ApplicationBuilder

from v3.camera.camera import Camera
from v3.detection.detector import Detector
from v3.recorder.recorder import Recorder
from v3.notifications.manager import NotificationManager
from threading import Thread
import logging

from v3.web.app import create_app

class Application:

    def __init__(self):

        print("Creating Application...")

        logging.getLogger("werkzeug").setLevel(logging.ERROR)

        self.state = AppState()

        #
        # Give the State access to the running application
        #

        self.state.application = self


        #
        # Build all application components
        #
        builder = ApplicationBuilder(self.state)

        self.components = builder.build()
        self.web = create_app(self)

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

    def get_status(self):

        status = {}

        for component in self.components:

            if hasattr(component, "get_status"):

                status[

                    component.__class__.__name__

                ] = component.get_status()

            else:

                status[

                    component.__class__.__name__

                ] = {

                    "status": component.status.name,

                }

        return status


    def run(self):

        print("Starting Application...")

        logging.getLogger("werkzeug").setLevel(logging.ERROR)

        try:

            #
            # Start Flask
            #
            Thread(

                target=self.web.run,

                kwargs={

                    "host": "0.0.0.0",

                    "port": 5001,

                    "debug": False,

                    "use_reloader": False,

                },

                daemon=True,

            ).start()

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

    def toggle_recording(self):

        self.recorder.toggle()