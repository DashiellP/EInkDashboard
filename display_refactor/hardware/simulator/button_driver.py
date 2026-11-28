import hardware.generic_hardware
import core.events as events

class ButtonDriver(hardware.generic_hardware.ButtonDriver):
    # use alternate keys instead of implementing hold logic
    tap_keys = ["1","2","3","4"]
    hold_keys = ["q","w","e","r"]

    def __init__(self, display_root):
        self.display_root = display_root
        self.display_root.bind("<KeyRelease>", self._on_release)
    
    def _handle_button_hold(self, button_index):
        print(f"HOLD {button_index}")
        print(self._on_input.receivers)
        self._on_input.send(events.ButtonEvent(events.ButtonEventKind.HOLD, button_index, 0))

    def _handle_button_release(self, button_index):
        print(f"TAP {button_index}")
        print(self._on_input.receivers)
        self._on_input.send(events.ButtonEvent(events.ButtonEventKind.TAP, button_index, 0))

    def _on_release(self, event):
        if event.keysym in self.tap_keys:
            self._handle_button_release(self.tap_keys.index(event.keysym))
        elif event.keysym in self.hold_keys:
            self._handle_button_hold(self.hold_keys.index(event.keysym))