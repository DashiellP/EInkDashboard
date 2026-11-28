from blinker import signal

class ButtonDriver():
    _button_hold_time = 1

    _on_input = signal("on-input")

    def __init__(self):
        pass

    def subscribe_to_input(self, callback):
        self._on_input.connect(callback)

    def unsubscribe_from_input(self, callback):
        self._on_input.disconnect(callback)