from dataclasses import dataclass
from datetime import datetime


@dataclass(slots=True)
class DetectionSession:

    id: int

    started: datetime

    last_detection: datetime

    ended: datetime | None = None

    detections: int = 0
