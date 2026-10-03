from typing import Any

from lecture_7.mdp import MDP
from lecture_7.step import Step

class DiceGameMDP(MDP):
    def start_state(self) -> Any:
        return "in"

    def successors(self, state: Any) -> list[Step]:
        return [
            Step(action="quit", prob=1, reward=10, state="end"),
            Step(action="stay", prob=1/3, reward=4, state="end"),
            Step(action="stay", prob=2/3, reward=4, state="in"),
        ]

    def is_end(self, state: Any) -> bool:
        return state == "end"

    def discount(self) -> float:
        return 1