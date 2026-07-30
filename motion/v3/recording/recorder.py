from v3.core.component import Component, ComponentPriority

from v3.camera.events import CameraStateChanged


class Recorder(Component):

    priority = ComponentPriority.RECORDER

    def __init__(self, state):

        super().__init__(state)

        print("Recorder created")

    def start(self):

        super().start()

        self.state.events.subscribe(

            CameraStateChanged,

            self.on_camera_state_changed,

        )

        print("Recorder started")

    def on_camera_state_changed(self, event):

        print(f"Recorder received {event}")

    def update(self):
        pass

    def stop(self):

        super().stop()

        print("Recorder stopped")
