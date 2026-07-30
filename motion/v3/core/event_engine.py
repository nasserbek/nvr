from v3.events.event import Event


class EventEngine:

    def process(self, detections):

        if not detections:
            return None

        return Event(

            name="motion",

            detections=detections

        )
