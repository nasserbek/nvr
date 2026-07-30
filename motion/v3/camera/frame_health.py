import numpy as np

from v3.camera.camera_state import CameraState


class FrameHealthChecker:

    WHITE_THRESHOLD = 245

    def check(self, frame):

        if frame is None:

            return CameraState.OFFLINE

        #
        # Average pixel value
        #

        mean = np.mean(frame)

        #
        # Almost completely white image
        #

        if mean > self.WHITE_THRESHOLD:

            return CameraState.DAMAGED

        return CameraState.ONLINE
