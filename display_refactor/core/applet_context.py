from typing import Callable
from dataclasses import dataclass
from core.config import Config

@dataclass
class AppletContext():
    config: Config
    request_redraw: Callable[[], None]