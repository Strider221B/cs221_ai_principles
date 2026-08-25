
from lecture_5.search_problem import SearchProblem
from lecture_5.solution import Solution
from lecture_5.search_problem import Step
from lecture_6.back_pointer import Backpointer
from lecture_6.priority_queue import PriorityQueue

def uniform_cost_search(problem: SearchProblem) -> tuple[Solution | None, int]:
    """
    Run Uniform Cost Search (UCS) on the specified search `problem`.
    Return the solution (sequence of steps) and the number of states explored.
    """
    # Frontier: states we've seen, still trying to figure out how the best way to get there
    # Priority represents the minimum cost to get there
    frontier = PriorityQueue()  # @stepover @inspect frontier

    # For each state we've reached, backpointer tells us how we got there
    backpointers: dict[Any, Backpointer] = {}  # @inspect backpointers
    num_explored = 0  # @inspect num_explored

    # Add the start state
    start_state = problem.start_state()  # @stepover
    frontier.update(start_state, 0.0)  # @stepover @inspect frontier

    while True:
        # Remove the state from the frontier with the lowest priority (theorem: priority = past_cost).
        state, past_cost = frontier.remove_min()  # @inspect state past_cost frontier @stepover
        if state is None and past_cost is None:
            return None, num_explored  # Found no solution

        num_explored += 1  # @inspect num_explored

        # Check if we've reached an end state; if so, extract solution.
        if problem.is_end(state):  # @stepover
            # Walk back the backpointers to get the actions
            steps = []  # @inspect steps @clear successor
            while state != start_state:
                backpointer = backpointers[state]
                steps.insert(0, Step(backpointer.action, backpointer.cost, state))  # Prepend @inspect steps
                state = backpointer.prev_state  # Go back @inspect state
            return Solution(steps=steps), num_explored

        # Expand from `state`, updating the frontier with each `new_state`
        for successor in problem.successors(state):  # @inspect successor @stepover
            if frontier.update(successor.state, past_cost + successor.cost):  # @stepover @inspect frontier
                # We found better way to get to `successor.state` --> update backpointer!
                backpointers[successor.state] = Backpointer(prev_state=state, action=successor.action, cost=successor.cost) 
