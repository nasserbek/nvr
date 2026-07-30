from collections import defaultdict
import traceback


class EventBus:

    def __init__(self):

        self._subscriptions = defaultdict(list)

    def subscribe(self, event_type, callback):

        self._subscriptions[event_type].append(callback)

    def publish(self, event):

        subscribers = self._subscriptions[type(event)]

        for callback in subscribers:

            try:

                callback(event)

            except Exception:

                print()

                print("========================================")
                print(" EventBus subscriber failed")
                print("========================================")

                print(f"Subscriber : {callback.__qualname__}")
                print(f"Event      : {type(event).__name__}")

                traceback.print_exc()

                print("========================================")
                print()

    def unsubscribe(self, event_type, callback):

        if callback in self._subscriptions[event_type]:
  
            self._subscriptions[event_type].remove(callback)

    def clear(self):

        self._subscriptions.clear()

    def subscriber_count(self, event_type):

        return len(self._subscriptions[event_type])
