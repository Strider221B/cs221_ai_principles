from lecture_5.search_problem import SearchProblem
from lecture_5.search_problem import Step

class LineSearchProblem(SearchProblem):
    def start_state(self) -> int:
        return 0

    def successors(self, state: int) -> list[Step]:
        successors = []
        if state >= -2:
            successors.append(Step(action="left", cost=1, state=state - 1))
        if state <= 2:
            successors.append(Step(action="right", cost=1, state=state + 1))
        return successors
    
    def is_end(self, state: int) -> bool:
        return state == 2
