import asyncio
from hardware.simulator import ButtonDriver, DisplayDriver, Display

class Hardware():
    def __init__(self):
        self.display = Display()
        self.display_driver = DisplayDriver(self.display)
        self.button_driver = ButtonDriver(self.display.root)