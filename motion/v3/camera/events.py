from dataclasses import dataclass
from datetime import datetime

from v3.core.event import Event
from v3.camera.camera_state import CameraState


@dataclass(slots=True)
class CameraStateChanged(Event):

    previous: CameraState | None
    current: CameraState

    def __str__(self):

        if self.previous is None:

            return f"Camera {self.current.name}"

        return f"Camera {self.previous.name} → {self.current.name}"




@dataclass(slots=True)

class FrameReady(Event):

    frame: object
