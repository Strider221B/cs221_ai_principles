from typing import Any

from lecture_7.mdp import MDP
from lecture_7.step import Step

class FlakyTramMDP(MDP):
    def __init__(self, num_locs: int, failure_prob: float):
        self.num_locs = num_locs
        self.failure_prob = failure_prob

    def start_state(self) -> Any:
        return 1

    def successors(self, state: Any) -> list[Step]:  # @inspect state
        successors = []

        # Walk
        if state + 1 <= self.num_locs:
            successors.append(Step(action="walk", prob=1, reward=-1, state=state + 1))  # @inspect successors

        # Tram
        if 2 * state <= self.num_locs:
            # Success: move to desired state
            successors.append(Step(action="tram", prob=1 - self.failure_prob, reward=-2, state=2 * state))  # @inspect successors
            # Failure: stay in the same state
            successors.append(Step(action="tram", prob=self.failure_prob, reward=-2, state=state))  # @inspect successors
        else:
            # Invalid action: just end, but penalize
            successors.append(Step(action="tram", prob=1, reward=-100, state=self.num_locs))  # @inspect successors

        return successors

    def is_end(self, state: Any) -> bool:
        return state == self.num_locs

    def discount(self) -> float:
        # No discounting for now
        return 1
