from dataclasses import dataclass, field
from typing import Any


@dataclass(slots=True)
class AppState:
    running: bool = True

    camera_connected: bool = False
    recording: bool = False
    person_detected: bool = False

    frame: Any = None
    detections: list = field(default_factory=list)

    fps: float = 0.0
