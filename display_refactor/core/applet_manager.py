import importlib
import pkgutil

from core.applet import Applet, AppletContext
from core.events import ButtonEventKind
from home.home import Home

class AppletManager():
    applets = {}

    HOME_BUTTON = 0
    _current_applet: Applet = None
    _applet_context: AppletContext
    _home: Applet

    def __init__(self, applet_context: AppletContext):
        self._applet_context = applet_context
        self._home = Home(self._applet_context)

    # NAVIGATION

    def handle_button_event(self, button_event):
        print(button_event)
        print(self._current_applet)
        if (not self.is_home() and button_event.index == self.HOME_BUTTON and button_event.kind == ButtonEventKind.HOLD):
            self.go_home()
        elif (self.is_home() and button_event.kind == ButtonEventKind.TAP):
            self.open_applet(f"weather")
        else:
            self._current_applet.on_button(button_event)

    def go_home(self):
        print("home")
        if not self.is_home() and self._current_applet is not None:
            self._current_applet.on_stop()
        self._current_applet = self._home
        self._applet_context.request_redraw()

    def open_applet(self, applet_id: str):
        if not self.is_home():
            self._current_applet.on_stop()
        print(applet_id)
        if not applet_id in self.applets.keys():
            raise KeyError("Invalid applet ID")
        self._current_applet = self.applets[applet_id]
        self._current_applet.on_start()
        self._applet_context.request_redraw()

    def is_home(self):
        return self._current_applet is self._home

    def get_current_view(self):
        return self._current_applet.current_view
        

    # APPLET LOADING

    def discover(self, package_name: str):
        package = importlib.import_module(package_name)

        return [
            module.name
            for module in pkgutil.iter_modules(
                package.__path__,
                prefix=f"{package_name}.",
            )
            if module.ispkg
        ]

    def load(self, module_name: str):
        module = importlib.import_module(module_name)

        factory = getattr(module, "create_applet", None)

        if not callable(factory):
            raise TypeError(
                f"{module_name} has no applet factory"
            )

        applet = factory(self._applet_context)
        return applet

    def register(self, applet: Applet):
        self.applets[applet.id] = applet

    def get(self, applet_id: str):
        return self.applets[applet_id]

    def init_applets(self, directories):
        available_applets = []
        first_applets = []
        for directory in directories:
            available_applets.extend(self.discover(directory))
        for module_name in available_applets:
            try:
                applet = self.load(module_name)
                self.register(applet)
                print(f"Loaded {applet.id}")
                if len(first_applets) < 4:
                    first_applets.append(applet)
            except Exception as e:
                print(e)
        self._home.set_applets(first_applets)