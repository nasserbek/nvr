from dataclasses import dataclass, field
from datetime import datetime

from v3.detection.detection import Detection
from v3.events.event_type import EventType


@dataclass(slots=True)
class Event:

    event_type: EventType

    detections: list[Detection] = field(default_factory=list)

    timestamp: datetime = field(default_factory=datetime.now)
