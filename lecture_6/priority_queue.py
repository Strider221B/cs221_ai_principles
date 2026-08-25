import heapq
from typing import Any

class PriorityQueue:
    """Data structure for supporting uniform cost search."""
    def __init__(self):
        self.DONE = -100000
        self.heap = []
        self.priorities = {}  # Map from state to priority

    def update(self, state: Any, new_priority: float) -> bool:
        """
        Insert `state` into the heap with priority `new_priority` if `state`
        isn't in the heap or `new_priority` is smaller than the existing
        priority.  Return whether the priority queue was updated.
        """
        old_priority = self.priorities.get(state)
        if old_priority is None or new_priority < old_priority:
            self.priorities[state] = new_priority
            heapq.heappush(self.heap, (new_priority, state))
            return True
        return False

    def remove_min(self):
        """Return (state with minimum priority, priority) or (None, None) if empty."""
        while len(self.heap) > 0:
            priority, state = heapq.heappop(self.heap)
            if self.priorities[state] == self.DONE:
                # Outdated priority, skip
                continue
            self.priorities[state] = self.DONE
            return state, priority

        # Nothing left...
        return None, None

    def asdict(self) -> dict[Any, float]:
        """Return the priorities without the DONE ones."""
        return dict((state, priority) for state, priority in self.priorities.items() if priority != self.DONE)
