from v3.detection.detection_result import DetectionResult


class DetectionFilter:

    def filter(
        self,
        detections: list[DetectionResult]
    ) -> list[DetectionResult]:

        filtered = []

        for det in detections:

            #
            # Filtering rules will go here
            #

            filtered.append(det)

        return filtered
