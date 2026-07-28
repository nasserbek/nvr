#!/usr/bin/env python3

import time


class Cooldown:

    def __init__(self, seconds):

        self.seconds = seconds

        self.last_trigger = 0

    def allow(self):

        now = time.time()

        if now - self.last_trigger >= self.seconds:

            self.last_trigger = now

            return True

        return False
