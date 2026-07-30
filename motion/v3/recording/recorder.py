from v3.core.component import Component, ComponentPriority

from v3.camera.events import CameraStateChanged

from v3.detection.events import DetectionsCreated

from v3.recording.recorder_state import RecorderState

from datetime import datetime

class Recorder(Component):

    priority = ComponentPriority.RECORDER

    def __init__(self, state):

        super().__init__(state)

        self.state_machine = RecorderState.IDLE

        self.last_detection = None

        print("Recorder created")

    def start(self):

        super().start()

        self.state.events.subscribe(

            CameraStateChanged,
            self.on_camera_state_changed,

        )
        self.state.events.subscribe(

            DetectionsCreated,
            self.on_camera_state_changed,

        )


        print("Recorder started")

    def on_detections_created(self, event):

      def on_detections_created(self, event):

          if len(event.detections):

              self.last_detection = datetime.now()

              if self.state_machine == RecorderState.IDLE:

                  self.start_recording()

    def start_recording(self):

        print("Recorder started recording")

        self.state_machine = RecorderState.RECORDING


    def on_camera_state_changed(self, event):

        print(f"Recorder received {event}")

    def update(self):
        pass

        if self.state_machine == RecorderState.RECORDING:

            if self.last_detection is not None:

                elapsed = (
                    datetime.now() -
                    self.last_detection
                ).total_seconds()

                if elapsed > 10:

                    self.stop_recording()


    def stop_recording(self):

        print("Recorder stopped recording")

        self.state_machine = RecorderState.IDLE

    def stop(self):

        super().stop()

        print("Recorder stopped")
