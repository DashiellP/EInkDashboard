import asyncio
from hardware.simulator import ButtonDriver, DisplayDriver, Display

class Hardware():
    def __init__(self):
        self.display = Display()
        self.display_driver = DisplayDriver(self._display)
        self.button_driver = ButtonDriver(self._display.root)