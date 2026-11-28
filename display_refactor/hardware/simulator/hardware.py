import asyncio
from hardware.simulator import ButtonDriver, DisplayDriver, Display

class Hardware():
    def __init__(self):
        self._display = Display()
        self._display_driver = DisplayDriver(self._display)
        self._button_driver = ButtonDriver(self._display.root)