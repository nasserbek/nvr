from datetime import datetime

from v3.core.component import Component
from v3.core.component import ComponentPriority

from v3.recorder.recorder_state import RecorderState


class Recorder(Component):

    priority = ComponentPriority.RECORDER

    def __init__(self, state):

        super().__init__(state)

        self.state.recorder_state = RecorderState.READY

        self.filename = ""

        self.start_time = None

        self.writer = None

    # ------------------------------------

    def start_recording(self):

        if self.state.recorder_state == RecorderState.RECORDING:

            return

        self.start_time = datetime.now()

        self.filename = self.start_time.strftime("%Y-%m-%d_%H-%M-%S.mp4")

        print(f"Recorder started -> {self.filename}")

        self.state.recorder_state = RecorderState.RECORDING

    # ------------------------------------

    def pause_recording(self):

        if self.state.recorder_state == RecorderState.READY:

            return

        print("Recorder paused")

        #
        # FFmpeg / VideoWriter
        # will be closed here later
        #

        self.state.recorder_state = RecorderState.READY

    # ------------------------------------

    def toggle(self):

        if self.state.recorder_state == RecorderState.READY:

            self.start_recording()

        else:

            self.pause_recording()

    # ------------------------------------

    def update(self):

        #
        # Nothing yet
        #

        pass

    # ------------------------------------

    def get_status(self):

        return {

            "state": self.state.recorder_state.value,

            "file": self.filename,

        }