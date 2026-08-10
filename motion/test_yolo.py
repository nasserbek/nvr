from ultralytics import YOLO
import numpy as np

print("Loading model...")
model = YOLO("yolov8n.pt")

print("Creating image...")
img = np.zeros((360, 640, 3), dtype=np.uint8)

print("Running inference...")

results = model.predict(
    source=img,
    device="cpu",
    verbose=True
)

print("DONE")
