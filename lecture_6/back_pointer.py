from dataclasses import dataclass
from typing import Any

@dataclass(frozen=True)
class Backpointer:
    """For a state, record how we got to it."""
    prev_state: Any   # Which state we came from
    action: Any       # Action we took from `prev_state`
    cost: float       # Cost of that action
