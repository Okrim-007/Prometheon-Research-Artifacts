from puzzle_state import PuzzleState
from solver import solve_puzzle


def main() -> None:
    # Initial puzzle state for wolf, goat, cabbage puzzle
    initial_left = {'wolf', 'goat', 'cabbage'}
    initial_right = set()
    boat_position = 'left'

    initial_state = PuzzleState(left_bank=initial_left, right_bank=initial_right, boat_position=boat_position)

    solve_puzzle(initial_state, log=False)


if __name__ == '__main__':
    main()
