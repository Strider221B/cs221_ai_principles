from dataclasses import dataclass

from lecture_7.step import Step

@dataclass
class Rollout:
    """Represents a rollout of an MDP (sequence of actions that produces a utility)."""
    steps: list[Step]
    discount: float
    utility: float  # Discounted sum of rewards

    def __init__(self, steps: list[Step], discount: float):
        self.steps = steps  # @inspect self.steps
        self.discount = discount  # @inspect self.discount
        self.utility = self.compute_utility(steps, discount) 

    @staticmethod
    def compute_utility(steps: list[Step], discount: float) -> float:
        """Computes the utility (discounted sum of rewards) of a rollout."""
        rewards = [step.reward * discount ** i for i, step in enumerate(steps)]  # @inspect rewards
        utility = sum(rewards)  # @inspect utility
        return utility
