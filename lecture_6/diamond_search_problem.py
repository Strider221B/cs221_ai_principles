from lecture_5.search_problem import SearchProblem
from lecture_5.search_problem import Step

class DiamondSearchProblem(SearchProblem):
    def __init__(self):
        # state -> state -> cost
        self.graph = {
            "A": {"B": 1, "C": 100},
            "B": {"A": 1, "C": 1, "D": 100},
            "C": {"A": 100, "B": 1, "D": 1},
            "D": {"B": 100, "C": 1},
        }

    def start_state(self) -> str:
        return "A"
    
    def successors(self, state: str) -> list[Step]:
        return [
            Step(action=new_state, cost=cost, state=new_state) \
            for new_state, cost in self.graph[state].items()
        ]
    

    def is_end(self, state: str) -> bool:
        return state == "D"
