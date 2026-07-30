from dataclasses import dataclass

from v3.core.event import Event
from v3.detection.detection_result import DetectionResult


@dataclass(slots=True)
class DetectionsCreated(Event):

    detections: list[DetectionResult]

    def __str__(self):

        return f"{len(self.detections)} detections"
