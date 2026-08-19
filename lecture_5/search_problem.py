from typing import Any

from lecture_5.step import Step

class SearchProblem:
    """Formally and fully represents a search problem."""
    def start_state(self) -> Any:
        raise NotImplementedError

    def successors(self, state: Any) -> list[Step]:
        raise NotImplementedError

    def is_end(self, state: Any) -> bool:
        raise NotImplementedError