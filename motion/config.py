"""
===========================================================
Motion Detection Module Configuration
Core Version : 1.0
===========================================================
"""

from pathlib import Path
import os
# Telegram notification
# Future Telegram Support
# ---------------------------------------------------------
TELEGRAM_ENABLED = True

TELEGRAM_TOKEN = "8724647196:AAH1x5aSFFLnqrKtyhtPL7jb_RPo1mGBaxQ"

TELEGRAM_CHAT_ID = "7306641630"


# Blynk notification
BLYNK_ENABLED = True

BLYNK_SERVER = "100.67.79.25"   # PI4

BLYNK_TOKEN = "_GchzfYCjfxrkm98Q4o5SJH68yEusG2Q"

DETECTOR_NAME = os.uname().nodename

# ---------------------------------------------------------
# RTSP Stream
# ---------------------------------------------------------
# ==========================================
# Notification cooldown
# ==========================================

NOTIFICATION_COOLDOWN = 900

# Snapshot folder

SNAPSHOT_DIR = "/opt/nvr-dashboard/motion/snapshots"

# Dashboard / Recorder stream
RTSP_STREAM = "rtsp://127.0.0.1:8554/camera1"
#DETECTOR_NAME = "CT104"

# ---------------------------------------------------------
# AI Stream
# ---------------------------------------------------------

# Dedicated stream for AI detection
# Recommended: use the camera substream (/1)

AI_STREAM = "rtsp://127.0.0.1:8554/camera1"
#CT!102 IP
#AI_STREAM = "rtsp://100.115.53.1:8554/camera1"

# AI frame size
AI_WIDTH = 640
AI_HEIGHT = 360

# FFmpeg executable
FFMPEG = "ffmpeg"
# ---------------------------------------------------------
# Detection
# ---------------------------------------------------------

YOLO_MODEL = "yolov8n.pt"

DETECT_CLASSES = ["person"]

CONFIDENCE = 0.45

# Process every Nth frame
FRAME_SKIP = 3

# Run AI every N seconds
DETECTION_INTERVAL = 5.0

# Email cooldown
NOTIFICATION_COOLDOWN = 900

# Snapshot directory
SNAPSHOT_DIR = "/opt/nvr-dashboard/motion/snapshots"

# ---------------------------------------------------------
# Cooldown
# ---------------------------------------------------------

# Minimum delay between two notifications (seconds)  3600 every hour
EMAIL_COOLDOWN = 900

# ---------------------------------------------------------
# Snapshot Directory
# ---------------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent

SNAPSHOT_DIR = BASE_DIR / "snapshots"

SNAPSHOT_DIR.mkdir(parents=True, exist_ok=True)

# ---------------------------------------------------------
# Email
# ---------------------------------------------------------

EMAIL_ENABLED = True

SMTP_SERVER = "smtp.gmail.com"

SMTP_PORT = 587

SMTP_USERNAME = "nvrct26@gmail.com"

SMTP_PASSWORD = "nbkh oeph lvga gtwe"

EMAIL_FROM = "nvrct26@gmail.com"

EMAIL_TO = "nvrct26@gmail.com"

EMAIL_SUBJECT = "Remote Camera NVR Alert"


# ---------------------------------------------------------
# Logging
# ---------------------------------------------------------

LOG_DETECTIONS = True

PRINT_DETECTIONS = True
