from hardware.generic_hardware import ButtonDriver, DisplayDriver, LedDriver

class Hardware():
    _button_driver: ButtonDriver
    _display_driver: DisplayDriver
    _led_driver: LedDriver