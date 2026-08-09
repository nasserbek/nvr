from v3.core.component import Component
from v3.core.component import Component, ComponentPriority
from v3.detection.yolo_engine import YOLOEngine
from v3.detection.filter import DetectionFilter
from v3.camera.camera_state import CameraState
from datetime import datetime
from v3.detection.events import DetectionsCreated


class Detector(Component):

    priority = ComponentPriority.DETECTOR

    def __init__(self, state):

        super().__init__(state)

        self.engine = YOLOEngine()
        self.filter = DetectionFilter()

        print("Detector created")

    def start(self):

        super().start()

        print("Detector started")

    def update(self):

        if self.state.camera_state is not CameraState.ONLINE:
            return
        
        frame = self.state.frame

        if frame is None:
            return

        #print("Detector received frame")

        detections = self.engine.detect(frame)

      #  print(f"YOLO returned {len(detections)} detections")

        detections = self.filter.filter(detections)

#        self.state.detections = detections

        self.state.events.publish(

            DetectionsCreated(

                timestamp=datetime.now(),

                source="Detector",

                detections=detections,

            )

        )

    def stop(self):

        super().stop()

        print("Detector stopped")

    def get_status(self):


        return {

            "model": "YOLO11n",

        }
