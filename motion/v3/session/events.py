from dataclasses import dataclass

from v3.core.event import Event

from v3.session.session import DetectionSession


@dataclass(slots=True)
class DetectionSessionStarted(Event):

    session: DetectionSession

    def __str__(self):

        return f"Session {self.session.id} started"


@dataclass(slots=True)
class DetectionSessionEnded(Event):

    session: DetectionSession

    def __str__(self):

        return f"Session {self.session.id} ended"
