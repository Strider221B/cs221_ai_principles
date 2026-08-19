from dataclasses import dataclass
from typing import Any

@dataclass(frozen=True)
class Step:
    """Represents taking an `action`, incurring some `cost` and ending up in a new `state`."""
    action: Any
    cost: float
    state: Any