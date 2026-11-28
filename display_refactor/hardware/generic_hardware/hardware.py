from hardware.generic_hardware import ButtonDriver, DisplayDriver, LedDriver

class Hardware():
    button_driver: ButtonDriver
    display_driver: DisplayDriver
    led_driver: LedDriver
    display = None