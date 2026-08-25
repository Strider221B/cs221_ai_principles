from lecture_5.search_problem import SearchProblem
from lecture_5.step import Step
from lecture_5.travel_state import TravelState

class LimitedTravelSearchProblem(SearchProblem):
    def __init__(self, num_locs: int, starting_tickets: int):
        self.num_locs = num_locs
        self.starting_tickets = starting_tickets

    def start_state(self) -> TravelState:
        """Start at location 1 with `self.starting_tickets` tickets."""
        return TravelState(loc=1, tickets=self.starting_tickets)

    def successors(self, state: TravelState) -> list[Step]:
        """Return possible actions and their costs and resulting states."""
        successors = []  # @inspect successors

        if state.loc + 1 <= self.num_locs:  # Can always walk
            successors.append(Step(action="walk", cost=1, state=TravelState(loc=state.loc + 1, tickets=state.tickets)))  # @inspect successors

        if state.tickets > 0 and 2 * state.loc <= self.num_locs:  # Can only take the tram if we have tickets
            # Remember to decrement the number of tickets
            successors.append(Step(action="tram", cost=2, state=TravelState(loc=2 * state.loc, tickets=state.tickets - 1)))  # @inspect successors

        return successors

    def is_end(self, state: TravelState) -> bool:
        # Have we reached the destination?  Don't care about how many tickets we have
        return state.loc == self.num_locs