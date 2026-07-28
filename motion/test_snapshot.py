from ffmpeg_reader import FFmpegReader
from snapshot import Snapshot

reader = FFmpegReader()
snap = Snapshot()

frame = reader.read()

path = snap.save(frame)

print(path)
