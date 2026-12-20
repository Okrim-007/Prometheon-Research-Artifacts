from src.puzzle_state import PuzzleState
from src.move import Move
from src.reasoning_system import ReasoningSystem
from src.ui import run_ui_loop


def main() -> None:
    # Initial puzzle state
    # Items: farmer, wolf, goat, cabbage
    # All start on left bank
    initial_left = ['farmer', 'wolf', 'goat', 'cabbage']
    initial_right = []
    boat_on_left = True

    state = PuzzleState(left_bank=initial_left, right_bank=initial_right, boat_on_left=boat_on_left)
    reasoning = ReasoningSystem()

    run_ui_loop(state, reasoning)


if __name__ == '__main__':
    main()