from enum import Enum, IntEnum, auto

from v3.core.status import ComponentStatus


class ComponentPriority(IntEnum):

    CAMERA = 100

    DETECTOR = 200

    SESSION = 250

    RECORDER = 300

    NOTIFICATIONS = 400


class Component:

    """
    Base class for every application component.
    """

    priority = 999

    def __init__(self, state):

        self.state = state

        self.status = ComponentStatus.CREATED

    def start(self):

        self.status = ComponentStatus.RUNNING

    def update(self):
        pass

    def stop(self):

        self.status = ComponentStatus.STOPPED

    @property
    def is_running(self):

        return self.status == ComponentStatus.RUNNING

    def status(self):

        return {

            "name": self.__class__.__name__,

            "priority": self.priority.name,

            "running": True,

        }
