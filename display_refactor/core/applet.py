from dataclasses import dataclass
from abc import abstractmethod, ABC
from typing import Any
from core.applet_context import AppletContext
from core.events import ButtonEvent
from core.view import View

class Applet(ABC):
    id: str
    name: str
    context: AppletContext

    current_view: View = None

    def __init__(self, context: AppletContext):
        self.context = context
        self.current_view = self.build_view()

    def on_start(self) -> None:
        pass

    def on_activate(self) -> None:
        pass

    def on_deactivate(self) -> None:
        pass

    def on_stop(self) -> None:
        pass

    def on_button(self, button_event: ButtonEvent) -> None:
        pass

    def refresh(self) -> None:
        pass

    @abstractmethod
    def build_view(self) -> View:
        return View(self.name, {})

    def build_preview(self) -> View | None:
        return View(self.name, {})

    def load_template_file(self, file_path: str):
        with open(file_path, "r", encoding="utf-8") as file:
            content = file.read()
            file.close()
        return content