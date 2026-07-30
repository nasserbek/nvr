from v3.core.status import ComponentStatus


class Component:
    """
    Base class for every application component.
    """

    def __init__(self, state):

        self.state = state
        self.status = ComponentStatus.CREATED

    def start(self):
        """Called once when the application starts."""

        self.status = ComponentStatus.RUNNING

    def update(self):
        """Called every iteration of the main loop."""
        pass

    def stop(self):
        """Called before the application exits."""

        self.status = ComponentStatus.STOPPED

    @property
    def is_running(self):
        return self.status == ComponentStatus.RUNNING
