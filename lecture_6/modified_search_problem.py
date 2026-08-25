from typing import Any

from lecture_5.search_problem import SearchProblem
from lecture_5.search_problem import Step
from lecture_6.heuristic import Heuristic

class ModifiedSearchProblem(SearchProblem):
    """A modified search problem where the costs are based on the `heuristic`."""
    def __init__(self, problem: SearchProblem, heuristic: Heuristic):
        self.problem = problem
        self.heuristic = heuristic
    
    def start_state(self) -> Any:
        return self.problem.start_state()

    def successors(self, state: Any) -> list[Step]:
        """Return the successors of `state`."""
        successors = []
        for successor in self.problem.successors(state):  # @inspect successor @stepover
            # Modify the cost using the heuristic
            modified_cost = successor.cost + self.heuristic(successor.state) - self.heuristic(state)  # @inspect modified_cost @stepover
            successors.append(Step(successor.action, modified_cost, successor.state))
        return successors
    
    def is_end(self, state: Any) -> bool:
        return self.problem.is_end(state)
