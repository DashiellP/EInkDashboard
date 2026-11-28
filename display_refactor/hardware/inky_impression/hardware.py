from hardware.inky_impression import ButtonDriver, DisplayDriver, LedDriver

class Hardware():
    display = None
    
    def __init__(self):
        self.led_driver = LedDriver()
        self.display_driver = DisplayDriver()
        self.button_driver = ButtonDriver()