# enums.py

from enum import Enum

class CommandType(Enum):
    RECORD = "record"
    SNAPSHOT = "snapshot"
    REBOOT = "reboot"
    CLEAR = "clear"


class NotifyTarget(Enum):
    EMAIL = "email"
    BLYNK = "blynk"
    TELEGRAM = "telegram"
    ALL = "all"