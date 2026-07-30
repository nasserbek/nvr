from v3.core.component import Component, ComponentPriority
from v3.camera.events import CameraStateChanged


class NotificationManager(Component):

    priority = ComponentPriority.NOTIFICATIONS

    def __init__(self, state):

        super().__init__(state)

        print("Notification Manager created")

    def start(self):

        super().start()

        self.state.events.subscribe(
            CameraStateChanged,
            self.on_camera_state_changed,
        )

        print("Notification Manager started")

    def on_camera_state_changed(self, event):
        print(event)
    def update(self):
        pass

    def stop(self):

        super().stop()

        print("Notification Manager stopped")

