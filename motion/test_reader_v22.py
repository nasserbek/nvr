import time
import cv2

from ffmpeg_reader import FFmpegReader

reader = FFmpegReader()

reader.start()

print("Waiting for frames...")

while True:

    frame = reader.get_frame()

    if frame is not None:

        cv2.imwrite("reader_v22.jpg", frame)

        print("Saved reader_v22.jpg")

        break

    time.sleep(0.1)

reader.stop()
