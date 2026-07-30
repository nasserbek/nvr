from v3.core.component import Component


class NotificationManager(Component):

    def __init__(self, state):
        super().__init__(state)

        print("Notification Manager created")

    def start(self):
        pass

    def update(self):

        event = self.state.event

        if event is None:
            return

        print(f"Notify because of {event.name}")

    def stop(self):
        pass
