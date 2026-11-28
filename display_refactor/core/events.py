from dataclasses import dataclass
from enum import Enum

class ButtonEventKind(Enum):
    TAP = 0
    HOLD = 1

@dataclass(frozen=True)
class ButtonEvent():
    kind: ButtonEventKind
    index: int
    held_time: float
