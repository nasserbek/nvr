from enum import Enum, auto


class EventType(Enum):

    MOTION = auto()

    CAMERA_OFFLINE = auto()

    CAMERA_ONLINE = auto()

    RECORDING_STARTED = auto()

    RECORDING_STOPPED = auto()
