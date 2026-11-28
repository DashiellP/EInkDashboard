import hardware.generic_hardware

class DisplayDriver(hardware.generic_hardware.DisplayDriver):
    def __init__(self, display):
        self._display = display

    def set_image(self, image, saturation=0.5):
        self._display.show(image)

    def get_display_info(self):
        return {
            "dimensions": (self._display.width, self._display.height)
        }

    def set_render_speed(self, speed):
        pass