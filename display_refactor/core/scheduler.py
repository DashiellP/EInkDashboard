from dataclasses import dataclass
from typing import Callable

@dataclass
class ScheduledTask():
    interval: int
    callback: Callable[[]]
    run_in_preview: bool = True
    run_in_background: bool = False

class Scheduler():
    pass