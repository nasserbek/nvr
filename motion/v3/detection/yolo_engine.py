from ultralytics import YOLO

import config

from v3.detection.detection_result import DetectionResult


class YOLOEngine:

    def __init__(self):

        print("Loading YOLO model...")

        self.model = YOLO(config.YOLO_MODEL)

        print("YOLO ready.")

    def detect(self, frame):

        results = self.model.predict(
            source=frame,
            conf=config.CONFIDENCE,
            device="cpu",
            verbose=False
        )

        detections = []

        for r in results:

            for box in r.boxes:

                cls = int(box.cls[0])

                detections.append(

                    DetectionResult(

                        label=self.model.names[cls],

                        confidence=float(box.conf[0]),

                        bbox=tuple(map(int, box.xyxy[0]))

                    )

                )

        return detections
