from core.applet_context import AppletContext
from core.applet_manager import AppletManager
from core.renderer import Renderer
from core.config import config
import core.events as Events
import threading

class App():
    _renderer: Renderer
    _applet_manager: AppletManager
    
    def __init__(self, hardware):
        self._thread = None
        self._hardware = hardware
        self._applet_context = AppletContext(
            config=config,
            request_redraw=self.request_redraw
        )
        self._applet_manager = AppletManager(self._applet_context)
        self._applet_manager.init_applets(["applets", "custom_applets"])
        self._renderer = Renderer(self._hardware.display_driver)
        self._hardware.button_driver.subscribe_to_input(self._handle_button_press)
        print("READY")
        self._applet_manager.go_home()

    def _handle_button_press(self, button_event: Events.ButtonEvent):
        print(button_event)
        self._applet_manager.handle_button_event(button_event)

    def start(self):
        self._thread = threading.Thread(
            target=self.run,
            name="AppThread",
        )
        self._thread.start()
        if self._hardware.display is not None:
            self._hardware.display.run()

    def run(self):
        while True:
            pass

    def request_redraw(self):
        view = self._applet_manager.get_current_view()
        self._renderer.render_view(view)
