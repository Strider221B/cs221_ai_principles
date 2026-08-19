from lecture_5.search_problem import SearchProblem
from lecture_5.step import Step

class TravelSearchProblem(SearchProblem):
    """An instance of a `SearchProblem` where you try to go from 1 to n in the least time."""
    def __init__(self, num_locs: int):
        self.num_locs = num_locs

    def start_state(self) -> int:
        # Where we start (location 1)
        return 1

    def successors(self, state: int) -> list[Step]:  # @inspect state
        """Return possible actions and their costs and resulting states."""
        successors = []  # @inspect successors

        if state + 1 <= self.num_locs:  # Stay within bounds?
            successors.append(Step(action="walk", cost=1, state=state + 1))  # @inspect successors

        if 2 * state <= self.num_locs:  # Stay within bounds?
            successors.append(Step(action="tram", cost=2, state=2 * state))  # @inspect successors

        return successors

    def is_end(self, state: int) -> bool:
        # Have we reached the destination?
        return state == self.num_locs
