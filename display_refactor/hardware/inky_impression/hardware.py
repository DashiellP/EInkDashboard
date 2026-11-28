from hardware.inky_impression import ButtonDriver, DisplayDriver, LedDriver

class Hardware():
    def __init__(self):
        self.led_driver = LedDriver()
        self._display_driver = DisplayDriver(self._display)
        self._button_driver = ButtonDriver(self._display.root)