from v3.core.event_bus import EventBus

class AppState:

    def __init__(self):


        self.running = True

        # Current camera frame
        self.frame = None

        # AI output
#        self.detections = []

        # Current event
        self.events = EventBus()
        # Recording
        self.recording = False

        # Camera status
        from v3.camera.camera_state import CameraState

        # Statistics
        self.fps = 0
