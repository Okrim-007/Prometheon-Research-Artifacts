from puzzle_state import PuzzleState
from reasoning_interface import ReasoningRequest, query_reasoning_system
from persistence import PuzzleHistory
from ui import run_cli


def main() -> None:
    # Initialize a simple 3x3 puzzle (8-puzzle) with a shuffled state
    initial_board = [
        [1, 2, 3],
        [4, 0, 6],
        [7, 5, 8]
    ]
    state = PuzzleState(initial_board)
    history = PuzzleHistory()

    while True:
        request = ReasoningRequest(state=state)
        response = query_reasoning_system(request)

        move = run_cli(state, history, response)
        if move is None:
            # Either puzzle solved or user quit
            break

        state.apply_move(move)

    print("Exiting puzzle solver.")


if __name__ == '__main__':
    main()
