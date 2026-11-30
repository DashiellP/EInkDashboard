from hardware.generic_hardware import ButtonDriver, DisplayDriver, LedDriver

class Hardware():
    button_driver: ButtonDriver = ButtonDriver()
    display_driver: DisplayDriver = DisplayDriver()
    led_driver: LedDriver = LedDriver()
    display = None