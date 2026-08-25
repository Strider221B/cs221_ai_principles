from lecture_5.search_problem import SearchProblem
from lecture_5.search_problem import Step

class GridSearchProblem(SearchProblem):
    def __init__(self, *rows: list[str]):
        # Remove spaces (which are just for readability)
        self.rows = [row.replace(" ", "") for row in rows]

    def start_state(self) -> str:
        for r in range(self.num_rows):
            for c in range(self.num_cols):
                if self.rows[r][c] == "S":
                    return (r, c)
        raise ValueError("No start state found")

    def is_valid(self, state: tuple[int, int]) -> bool:
        """Check if a state is valid."""
        r, c = state
        return 0 <= r < self.num_rows and \
               0 <= c < self.num_cols and \
               self.rows[r][c] != "#"
    
    def successors(self, state: tuple[int, int]) -> list[Step]:
        """Return the successors of a state (up, down, left, right)."""
        r, c = state
        successors = []
        if self.is_valid((r + 1, c)):
            successors.append(Step(action="down", cost=1, state=(r + 1, c)))
        if self.is_valid((r - 1, c)):
            successors.append(Step(action="up", cost=1, state=(r - 1, c)))
        if self.is_valid((r, c + 1)):
            successors.append(Step(action="right", cost=1, state=(r, c + 1)))
        if self.is_valid((r, c - 1)):
            successors.append(Step(action="left", cost=1, state=(r, c - 1)))
        return successors

    def is_end(self, state: tuple[int, int]) -> bool:
        """Check if a state is an end state."""
        r, c = state
        return self.rows[r][c] == "E"

    @property
    def num_rows(self) -> int:
        return len(self.rows)
    
    @property
    def num_cols(self) -> int:
        return len(self.rows[0])
