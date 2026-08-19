from dataclasses import dataclass

@dataclass(frozen=True)
class TravelState:
    """Represents the state of the `LimitedTravelSearchProblem`, where you are at `loc` and have `tickets` left."""
    loc: int
    tickets: int

    def __lt__(self, other: 'TravelState') -> bool:
        # This can be arbitrary - only used because we put it in the priority queue
        return self.loc < other.loc