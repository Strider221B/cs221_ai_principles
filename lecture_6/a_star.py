
from lecture_5.search_problem import SearchProblem
from lecture_5.solution import Solution
from lecture_5.search_problem import Step
from lecture_6.modified_search_problem import ModifiedSearchProblem
from lecture_6.heuristic import Heuristic
from lecture_6.ucs import uniform_cost_search

def astar_search(problem: SearchProblem, heuristic: Heuristic) -> tuple[Solution | None, int]:
    """Just wrap the problem and return the solution."""
    modified_problem = ModifiedSearchProblem(problem, heuristic)  # @stepover
    modified_solution, num_explored = uniform_cost_search(modified_problem)  # @stepover @inspect modified_solution num_explored

    # The actions are correct but the costs are still the modified costs!
    # Need to get the original costs from the modified solution.
    state = problem.start_state()  # @inspect state @stepover
    steps = []  # @inspect steps
    for step in modified_solution.steps:  # step: state ----> step.state @inspect step
        modified_cost = step.cost  # @inspect modified_cost
        # Recall: modified_cost = original_cost + heuristic(step.state) - heuristic(state)
        original_cost = modified_cost - heuristic(step.state) + heuristic(state)  # @inspect original_cost @stepover
        steps.append(Step(step.action, original_cost, step.state))  # @inspect steps
        state = step.state
    solution = Solution(steps=steps)
    return solution, num_explored
