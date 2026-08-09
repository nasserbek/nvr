from v3.core.component import Component
from v3.core.component import ComponentPriority

from v3.session.session import DetectionSession
from v3.session.events import DetectionSessionStarted

from v3.detection.events import DetectionsCreated
from datetime import timedelta

from v3.session.events import (
    DetectionSessionStarted,
    DetectionSessionEnded,
)


class DetectionSessionManager(Component):

    priority = ComponentPriority.SESSION

    def __init__(self, state):

        super().__init__(state)

        self.current_session = None
        self.next_session_id = 1
        self.session_timeout = timedelta(seconds=10)
        print("Detection Session Manager created")


    def start(self):

#        print("Detection Session Manager started")

        self.state.events.subscribe(
            DetectionsCreated,
            self.on_detections,
        )


    def on_detections(self, event):

        detection_count = len(event.detections)

        #
        # Nothing detected
        #

        if detection_count == 0:

            #
            # No active session
            #

            if self.current_session is None:

            #    print("Session Manager: no detections")

                return

            #
            # Session still active?
            #

            elapsed = event.timestamp - self.current_session.last_detection

            if elapsed < self.session_timeout:

       #         print(
       #             f"Session {self.current_session.id} waiting "
       #             f"{elapsed.seconds}s"
       #         )

                return

            #
            # Session finished
            #

            self.current_session.ended = event.timestamp

       #     print(f"Session {self.current_session.id} ENDED")

            self.state.events.publish(

                DetectionSessionEnded(

                    timestamp=event.timestamp,

                    source="SessionManager",

                    session=self.current_session,

                )

            )

            self.current_session = None

            return


        #
        # First detection starts a session
        #

        if self.current_session is None:

            self.current_session = DetectionSession(

                id=self.next_session_id,

                started=event.timestamp,

                last_detection=event.timestamp,

            )

            self.current_session.detections = detection_count

            self.state.events.publish(

                DetectionSessionStarted(

                    timestamp=event.timestamp,

                    source="SessionManager",

                    session=self.current_session,

                )

            )

            self.next_session_id += 1

      #      print(
       #         f"Session {self.current_session.id} STARTED "
      #          f"({detection_count} detections)"
       #     )

            return

        #
        # Existing session
        #

        self.current_session.last_detection = event.timestamp

        self.current_session.detections += detection_count

        print(
            f"Session {self.current_session.id}: "
            f"{self.current_session.detections} detections total"
        )


    def update(self):

        pass


    def stop(self):

        print("Detection Session Manager stopped")


    def get_status(self):

        if self.current_session is None:

            return {

                "active": False,

                "next_session": self.next_session_id,

            }

        return {

            "active": True,

            "session_id": self.current_session.id,

            "detections": self.current_session.detections,

        }
