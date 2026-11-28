import abc

class DisplayDriver():

    @abc.abstractmethod
    def set_image(self, image, saturation=0.5):
        pass

    @abc.abstractmethod
    def get_display_info(self):
        pass

    def set_render_speed(self, speed):
        pass