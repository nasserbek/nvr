from dataclasses import dataclass


@dataclass(slots=True)
class DetectionResult:
    """
    Represents one object detected by the AI.
    """

    label: str
    confidence: float
    bbox: tuple[int, int, int, int]
