from puzzle_state import PuzzleState
from move import Move
from reasoning_client import ReasoningClient
from persistence import save_state, load_state
from ui import UI
from reasoning_request import ReasoningRequest

class SolvePuzzleFlow:
    def __init__(self):
        self.ui = UI()
        self.client = ReasoningClient()

    def run(self) -> None:
        # Load saved state or initialize
        state = load_state()
        if state is None:
            # Initialize classic puzzle
            left_bank = {'wolf', 'sheep', 'cabbage', 'shepherd'}
            right_bank = set()
            boat_on_left = True
            state = PuzzleState(left_bank, right_bank, boat_on_left)

        # Define goal state
        goal_state = PuzzleState(set(), {'wolf', 'sheep', 'cabbage', 'shepherd'}, False)

        self.ui.display_state(state)

        # Request reasoning for solution
        request = ReasoningRequest(state, goal_state)
        response = self.client.send_request(request)

        if not response.solution_sequence:
            print('No solution found or puzzle not recognized by reasoning system.')
            return

        # Play through solution
        for move in response.solution_sequence:
            self.ui.display_state(state)
            print(f"Next move: Move {move.item} from {'left' if move.from_left else 'right'} bank")
            # Apply move
            if move.item == 'none':
                # Move boat alone
                state = state.move_nothing()
            else:
                # Move item
                if move.from_left != state.boat_on_left:
                    print('Invalid move: boat not on the correct side for this move.')
                    break
                state = state.move_item(move.item)

            save_state(state)

        self.ui.display_state(state)
        self.ui.notify_completion()


if __name__ == '__main__':
    flow = SolvePuzzleFlow()
    flow.run()
