from v3.core.component import Component, ComponentPriority

from v3.camera.events import CameraStateChanged
from v3.session.events import (
    DetectionSessionStarted,
    DetectionSessionEnded,
)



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


        self.state.events.subscribe(
            DetectionSessionStarted,
            self.on_session_started,
        )

        self.state.events.subscribe(
            DetectionSessionEnded,
            self.on_session_ended,
        )

        print("Notification Manager started")

    def on_session_ended(self, event):

          print(

             f"NotificationManager: Session "

             f"{event.session.id} ended"

         )


    def on_camera_state_changed(self, event):

        print(event)


    def on_session_started(self, event):

        print(
            f"NotificationManager: Session {event.session.id} started"
        )


    def update(self):

        pass


    def stop(self):

        super().stop()

        print("Notification Manager stopped")
