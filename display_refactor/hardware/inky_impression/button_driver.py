from gpiozero import Button
from blinker import signal
from dataclasses import dataclass
from enum import Enum

import hardware.generic_hardware
import core.events as events

class ButtonDriver(hardware.generic_hardware.ButtonDriver):
    _button_pins = {
        5: 0,
        6: 1,
        16: 2,
        24: 3,
    }

    _button_bounce_time = 0.1

    buttons = []
    button_hold_states = [False, False, False, False]

    def __init__(self):
        for pin in self._button_pins:
            button = Button(pin=pin, bounce_time=self._button_bounce_time, hold_time=self._button_hold_time)
            self.buttons.append(button)
            button.when_held = lambda button : self._handle_button_hold(button)
            button.when_released = lambda button : self._handle_button_release(button)
    
    def _handle_button_hold(self, button):
        button_index = self._button_pins[button.pin.number]
        self.button_hold_states[button_index] = True
        self._on_input.send(events.ButtonEvent(events.ButtonEventKind.HOLD, button_index, button.active_time))

    def _handle_button_release(self, button):
        button_index = self._button_pins[button.pin.number]
        if not self.button_hold_states[button_index]:
            self._on_input.send(events.ButtonEvent(events.ButtonEventKind.TAP, button_index, button.active_time))
        self.button_hold_states[button_index] = False