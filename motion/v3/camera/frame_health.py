import numpy as np

from v3.camera.camera_state import CameraState


class FrameHealthChecker:

    WHITE_THRESHOLD = 245

    DAMAGE_FRAMES = 30
    RECOVERY_FRAMES = 10

    def __init__(self):

        self.white_frames = 0
        self.good_frames = 0

    def check(self, frame):

        if frame is None:

            self.white_frames = 0
            self.good_frames = 0

            return CameraState.OFFLINE

        mean = np.mean(frame)

        #
        # White image
        #

        if mean > self.WHITE_THRESHOLD:

            self.white_frames += 1
            self.good_frames = 0

            if self.white_frames >= self.DAMAGE_FRAMES:

                return CameraState.DAMAGED

            return CameraState.ONLINE

        #
        # Good image
        #

        self.good_frames += 1
        self.white_frames = 0

        return CameraState.ONLINE
