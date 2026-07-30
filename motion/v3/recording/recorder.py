from v3.core.component import Component


class Recorder(Component):

    def __init__(self, state):

        super().__init__(state)

        print("Recorder created")

    def start(self):

        super().start()

    def update(self):

        event = self.state.event

        if event is None:
            return

        print(f"Recording because of {event.name}")

        #
        # Recording code will go here
        #

    def stop(self):

        super().stop()
