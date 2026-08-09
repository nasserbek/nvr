from flask import render_template
from flask import jsonify
import cv2
import time
from flask import Response



def mjpeg_stream(application):

    while True:

        frame = application.state.frame

        if frame is None:

            time.sleep(0.05)

            continue


        cv2.imwrite("/tmp/frame.jpg", frame)

        ok, jpeg = cv2.imencode(".jpg", frame)

        if not ok:

            continue

        yield (
            b"--frame\r\n"
            b"Content-Type: image/jpeg\r\n\r\n"
            + jpeg.tobytes()
            + b"\r\n"
        )

def register_routes(app, application):

    @app.route("/")

    def index():


        return render_template(
            "dashboard.html",
            status=application.get_status(),
        )


    @app.route("/api/status")

    def api_status():

        return jsonify(

            application.get_status()

        )

    @app.route("/video")

    def video():
    #    print("VIDEO ROUTE CALLED")

        return Response(
 
            mjpeg_stream(application),

            mimetype="multipart/x-mixed-replace; boundary=frame"

        )

    @app.route("/api/record/toggle")

    def toggle_recording():

        print("RECORD ROUTE CALLED")

        application.toggle_recording()

        return "OK"