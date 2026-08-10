#!/usr/bin/env python3

import os
from datetime import datetime
import cv2

import config


class Snapshot:

    def __init__(self):

        os.makedirs(config.SNAPSHOT_DIR, exist_ok=True)

    def save(self, frame):

        filename = datetime.now().strftime(
            "%Y-%m-%d_%H-%M-%S.jpg"
        )

        path = os.path.join(
            config.SNAPSHOT_DIR,
            filename
        )

        cv2.imwrite(path, frame)

        return path
