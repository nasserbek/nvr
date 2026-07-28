from ffmpeg_reader import FFmpegReader
from yolo_engine import YOLOEngine

reader = FFmpegReader()

yolo = YOLOEngine()

frame = reader.read()

detections = yolo.detect(frame)

print()

print("Detections:")

print(detections)
