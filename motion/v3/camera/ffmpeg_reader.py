#!/usr/bin/env python3

"""
Detector V2.2
Threaded FFmpeg Reader
"""

import subprocess
import threading
import time

import numpy as np


FFmpegConnected = False
FFmpegClear     = False
class FFmpegReader:

    def __init__(self, camera):

        self.camera = camera

        self.width = self.camera.ai_width

        self.height = self.camera.ai_height

        self.frame_size = self.width * self.height * 3

        self.process = None

        self.latest_frame = None

        self.lock = threading.Lock()

        self.running = False

        self.thread = None
        
    # ----------------------------------------------------

    def _start_ffmpeg(self):

        cmd = [

            "ffmpeg",

            "-hide_banner",

            "-loglevel", "error",

            "-rtsp_transport", "tcp",

            "-fflags", "nobuffer",

            "-flags", "low_delay",

            "-i", self.camera.mediamtx_url,
  
            "-an",

            "-sn",

            "-dn",

            "-vf", f"scale={self.width}:{self.height}",

            "-pix_fmt", "bgr24",

            "-f", "rawvideo",

            "-"

        ]

        #print("Starting FFmpeg...")

        self.process = subprocess.Popen(

            cmd,

            stdout=subprocess.PIPE,

            stderr=subprocess.DEVNULL,

            bufsize=self.frame_size * 4

        )

    # ----------------------------------------------------

    def _reader_loop(self):

        while self.running:

            try:

                if self.process is None:

                    self._start_ffmpeg()

                raw = self.process.stdout.read(self.frame_size)

                if len(raw) != self.frame_size:

                    raise RuntimeError("Incomplete frame")


                raw = b""

                while len(raw) < self.frame_size:

                    chunk = self.process.stdout.read(
                        self.frame_size - len(raw)
                    )

                    if not chunk:
                        raise RuntimeError("FFmpeg stream ended")

                    raw += chunk    

                frame = np.frombuffer(

                    raw,

                    dtype=np.uint8

                ).reshape(

                    self.height,

                    self.width,

                    3

                )
                FFmpegConnected = True
                FFmpegClear     = True
                with self.lock:

                    self.latest_frame = frame.copy()
               

            except Exception:

                print("FFmpeg disconnected. Reconnecting...")

                self._restart_ffmpeg()
                FFmpegConnected = False

                time.sleep(2)

    # ----------------------------------------------------

    def _restart_ffmpeg(self):

        try:

            if self.process:

                self.process.kill()

        except Exception:
            FFmpegClear     = False
            pass

        self.process = None

    # ----------------------------------------------------

    def start(self):

        if self.running:

            return

        self.running = True

        self.thread = threading.Thread(

            target=self._reader_loop,

            daemon=True

        )

        self.thread.start()

    # ----------------------------------------------------

    def get_frame(self):

        with self.lock:

            if self.latest_frame is None:

                return None

            return self.latest_frame.copy()

    # ----------------------------------------------------

    def stop(self):

        self.running = False

        if self.thread:

            self.thread.join(timeout=2)

        self._restart_ffmpeg()

    # ----------------------------------------------------

    def __del__(self):

        self.stop()
