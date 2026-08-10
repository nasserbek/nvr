from flask import (
    Flask,
    render_template,
    jsonify,
    request,
    send_from_directory
)
import json
import os
import shutil
import subprocess
import requests
from pathlib import Path
from datetime import datetime



app = Flask(__name__)


# ----------------------------------------------------
# Configuration
# ----------------------------------------------------

# ----------------------------------------------------
# Dashboard Configuration
# ----------------------------------------------------

CONFIG_FILE = Path("/opt/nvr-dashboard/dashboard_config.json")


def load_config():
    with open(CONFIG_FILE, "r") as f:
        return json.load(f)


CONFIG = load_config()

CAMERAS = CONFIG.get("cameras", [])

if not CAMERAS:
    raise RuntimeError("No cameras configured")

CAMERA = CAMERAS[0]

CAMERA_ID = CAMERA["id"]
CAMERA_NAME = CAMERA["name"]

RECORDINGS = Path(
    CAMERA.get(
        "recordings",
        f"/mnt/recordings/{CAMERA_ID}"
    )
)

MEDIAMTX_PATH = CAMERA["mediamtx_path"]

MEDIAMTX_API = "http://127.0.0.1:9997/v3/paths/list"

SNAPSHOT_DIR = RECORDINGS / "snapshots"

SNAPSHOT_DIR.mkdir(
    parents=True,
    exist_ok=True
)



# ----------------------------------------------------
# Helpers
# ----------------------------------------------------

def tailscale_ip():
    try:
        return subprocess.check_output(
            ["tailscale", "ip", "-4"],
            text=True
        ).splitlines()[0]
    except Exception:
        return "127.0.0.1"


def camera_status():

    try:

        r = requests.get(
            MEDIAMTX_API,
            timeout=2
        )

        data = r.json()

        item = None

        for path in data.get("items", []):
            if path.get("name") == MEDIAMTX_PATH:
                item = path
                break

        if item is None:
            return {
                "online": False,
                "video": "-",
                "audio": "-",
                "viewers": 0
            }

        tracks = item.get("tracks", [])

        return {

            "online": item.get("online", False),

            "video": tracks[0] if len(tracks) else "-",

            "audio": tracks[1] if len(tracks) > 1 else "-",

            "viewers": len(item.get("readers", []))

        }

    except Exception:

        return {

            "online": False,

            "video": "-",

            "audio": "-",

            "viewers": 0

        }


def recording_list():

    files = []

    if not RECORDINGS.exists():
        return files

    for f in RECORDINGS.iterdir():

        if not f.is_file():
            continue

        if f.name.startswith(".nfs"):
            continue

        if f.suffix.lower() != ".mp4":
            continue

        stat = f.stat()

        files.append({

            "name": f.name,

            "size": round(
                stat.st_size / 1024 / 1024,
                1
            ),

            "date": datetime.fromtimestamp(
                stat.st_mtime
            ).strftime("%Y-%m-%d %H:%M:%S"),

            "time": stat.st_mtime

        })

    files.sort(

        key=lambda x: x["time"],

        reverse=True

    )

    return files


def disk_info():

    total, used, free = shutil.disk_usage(
        RECORDINGS.parent
    )

    return {

        "total": round(total / 1024**3, 1),

        "used": round(used / 1024**3, 1),

        "free": round(free / 1024**3, 1),

        "percent": round(
            used * 100 / total
        )

    }

# ----------------------------------------------------
# Dashboard
# ----------------------------------------------------

@app.route("/")
def index():

    return render_template(

        "index.html",

        tailscale=tailscale_ip(),

        camera=CAMERA_NAME,

        camera_id=CAMERA_ID,

        recordings=recording_list()

    )


@app.route("/settings")
def settings():

    return render_template(

        "settings.html",

        camera=CAMERA_NAME,

        tailscale=tailscale_ip()

    )


# ----------------------------------------------------
# API
# ----------------------------------------------------

@app.route("/api/status")
def api_status():

    return jsonify(

        camera_status()

    )


@app.route("/api/recordings")
def api_recordings():

    return jsonify(

        recording_list()

    )


@app.route("/api/disk")
def api_disk():

    return jsonify(

        disk_info()

    )


# ----------------------------------------------------
# Playback / Download
# ----------------------------------------------------

@app.route("/recordings/<path:filename>")
def recording(filename):

    return send_from_directory(

        RECORDINGS,

        filename,

        as_attachment=False

    )


@app.route("/download/<path:filename>")
def download(filename):

    return send_from_directory(

        RECORDINGS,

        filename,

        as_attachment=True

    )

# ----------------------------------------------------
# Rename Recording
# ----------------------------------------------------

@app.route("/rename", methods=["POST"])
def rename_recording():

    try:

        data = request.get_json()

        if not data:

            return jsonify(
                success=False,
                error="Missing JSON body"
            ), 400

        old_name = os.path.basename(
            data.get("old", "")
        )

        new_name = os.path.basename(
            data.get("new", "")
        )

        if not old_name or not new_name:

            return jsonify(
                success=False,
                error="Missing filename"
            ), 400

        if not new_name.lower().endswith(".mp4"):

            new_name += ".mp4"

        old_file = RECORDINGS / old_name
        new_file = RECORDINGS / new_name

        if not old_file.exists():

            return jsonify(
                success=False,
                error="Recording not found"
            ), 404

        if new_file.exists():

            return jsonify(
                success=False,
                error="A file with that name already exists"
            ), 409

        old_file.rename(new_file)

        return jsonify(
            success=True
        )

    except Exception as e:

        return jsonify(
            success=False,
            error=str(e)
        ), 500


# ----------------------------------------------------
# Delete Recording
# ----------------------------------------------------

@app.route("/delete/<path:filename>", methods=["POST"])
def delete_recording(filename):

    try:

        filename = os.path.basename(filename)

        file = RECORDINGS / filename

        if not file.exists():

            return jsonify(
                success=False,
                error="Recording not found"
            ), 404

        file.unlink()

        return jsonify(
            success=True
        )

    except Exception as e:

        return jsonify(
            success=False,
            error=str(e)
        ), 500


# ----------------------------------------------------
# Refresh Helpers
# ----------------------------------------------------

@app.route("/api/ping")
def api_ping():

    return jsonify(
        success=True,
        timestamp=datetime.now().isoformat()
    )

# ----------------------------------------------------
# Snapshot
# ----------------------------------------------------

@app.route("/api/snapshot", methods=["POST"])
def snapshot():

    try:

        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

        filename = f"snapshot_{timestamp}.jpg"

        outfile = SNAPSHOT_DIR / filename

        # Placeholder implementation.
        # Replace this with ffmpeg when you're ready:
        #
        # ffmpeg -y -i rtsp://... -frames:v 1 outfile

        outfile.touch()

        return jsonify(

            success=True,

            file=filename

        )

    except Exception as e:

        return jsonify(

            success=False,

            error=str(e)

        ), 500


# ----------------------------------------------------
# Recording Controls
# ----------------------------------------------------

RECORDING = False


@app.route("/api/record/start", methods=["POST"])
def start_recording():

    global RECORDING

    RECORDING = True

    return jsonify(

        success=True,

        recording=True

    )


@app.route("/api/record/stop", methods=["POST"])
def stop_recording():

    global RECORDING

    RECORDING = False

    return jsonify(

        success=True,

        recording=False

    )


# ----------------------------------------------------
# Settings
# ----------------------------------------------------

SETTINGS = {

    "camera_ip": "",

    "record_duration": 300,

    "retention_days": 30,

    "schedule": "24/7"

}


@app.route("/api/settings")
def api_settings():

    return jsonify(SETTINGS)


@app.route("/api/settings", methods=["POST"])
def save_settings():

    global SETTINGS

    try:

        data = request.get_json()

        if not isinstance(data, dict):

            return jsonify(

                success=False,

                error="Invalid settings"

            ), 400

        SETTINGS.update(data)

        return jsonify(

            success=True,

            settings=SETTINGS

        )

    except Exception as e:

        return jsonify(

            success=False,

            error=str(e)

        ), 500


# ----------------------------------------------------
# Error Handlers
# ----------------------------------------------------

@app.errorhandler(404)
def not_found(error):

    return jsonify(

        success=False,

        error="Not found"

    ), 404


@app.errorhandler(500)
def internal_error(error):

    return jsonify(

        success=False,

        error="Internal server error"

    ), 500


# ----------------------------------------------------
# Health Check
# ----------------------------------------------------

@app.route("/health")
def health():

    return jsonify({

        "success": True,

        "application": "Remote Camera NVR",

        "camera": CAMERA_NAME,

        "recordings": str(RECORDINGS),

        "online": camera_status()["online"]

    })

@app.post("/api/delete_selected")
def delete_selected():

    data = request.get_json(force=True)

    files = data.get("files", [])

    print("FILES RECEIVED:", files)

    deleted = 0

    for f in files:

        p = RECORDINGS / f

        try:
            p.resolve().relative_to(RECORDINGS.resolve())
        except Exception:
            continue

        if p.exists():
            p.unlink()
            deleted += 1

    print("DELETED:", deleted)

    return {"deleted": deleted}



# ----------------------------------------------------
# Main
# ----------------------------------------------------

if __name__ == "__main__":

    app.run(

        host="0.0.0.0",

        port=5000,

        threaded=True,

        debug=False

    )


