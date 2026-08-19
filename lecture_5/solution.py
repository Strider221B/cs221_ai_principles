from dataclasses import dataclass
from lecture_5.step import Step

@dataclass
class Solution:
    """Represents a solution to a search problem (sequence of actions that produces a cost)."""
    steps: list[Step]
    cost: float

    def __init__(self, steps: list[Step]):
        self.steps = steps  # @inspect self.steps
        # The cost of a solution is the sum of the costs of the actions
        costs = [step.cost for step in steps]  # @inspect costs
        self.cost = sum(costs) 
