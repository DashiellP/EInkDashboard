from hardware.inky_impression import ButtonDriver, DisplayDriver, LedDriver

class Hardware():
    def __init__(self):
        self.led_driver = LedDriver()
        self.display_driver = DisplayDriver(self._display)
        self.button_driver = ButtonDriver(self._display.root)
        self.display = None