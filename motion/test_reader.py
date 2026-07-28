from ffmpeg_reader import FFmpegReader
import cv2
import time

reader = FFmpegReader()
reader.start()

print("Waiting for frames...")
time.sleep(3)

frame = reader.get_frame()

if frame is None:
    print("No frame received")
else:
    cv2.imwrite("reader_test.jpg", frame)
    print("Saved reader_test.jpg")

reader.stop()
