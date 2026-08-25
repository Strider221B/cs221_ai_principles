from typing import Any

from lecture_5.search_problem import SearchProblem
from lecture_5.solution import Solution

class DPSearch:

    def __init__(self, problem: SearchProblem):
        """Perform exhaustive search on `problem` to find the minimum cost solution."""
        self._problem = problem
        self._num_explored = 0
        self._cache = {}

    def search(self) -> tuple[Solution | None, int]:
    
        # Keep track of how many states we've explored (time complexity)
        self._num_explored = 0  # @inspect num_explored
        self._cache = {}
    
        state = self._problem.start_state()  # @inspect state @stepover
        solution = self._future_solution(state)  # @inspect cache solution num_explored
        return solution, self._num_explored, self._cache

    def _future_solution(self, state: Any) -> Solution:  # @inspect state
        """Return the best solution from `state` (its cost is the future cost)."""
        # Keep track of how many states we've explored

        if state in self._cache:
            return self._cache[state]
        
        self._num_explored += 1  # @inspect num_explored

        if self._problem.is_end(state):  # @stepover
            # Base: already at the end, don't need to take any more actions
            best_solution = Solution(steps=[])  # @inspect best_solution @stepover
        else:
            # Where can we go?
            successors = self._problem.successors(state)  # @inspect successors @stepover
            # Flesh each successor out recursively into a solution
            solutions = []  # @inspect solutions
            for first_step in successors:  # @inspect first_step
                future_steps = self._future_solution(first_step.state).steps  # @inspect future_successors
                solutions.append(Solution(steps=[first_step] + future_steps))  # @inspect solutions @stepover
            # Pick the best one
            best_solution = min(solutions, key=lambda x: x.cost)  # @inspect best_solution @stepover

        self._cache[state] = best_solution
        return best_solution
