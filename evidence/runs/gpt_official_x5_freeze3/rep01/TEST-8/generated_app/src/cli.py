from src.entities import PuzzleState
from src.puzzle_manager import PuzzleManager
from src.reasoning_client import request_next_move
from src.validator import validate_move
from typing import Optional
import sys


def main() -> None:
    # Initial puzzle state: scrambled 3x3 sliding puzzle
    initial_board = [
        [1, 2, 3],
        [4, 0, 6],
        [7, 5, 8]
    ]

    state = PuzzleState(board=initial_board)
    manager = PuzzleManager(initial_state=state)

    print("Initial puzzle state:")
    print(state)
    print()

    max_steps = 50  # prevent infinite loops
    step = 0

    while not manager.is_solved() and step < max_steps:
        move = request_next_move(manager.current_state)
        if move is None:
            print("No move returned by reasoning system. Stopping.")
            break

        if not validate_move(manager.current_state, move):
            print(f"Invalid move received and rejected: {move}")
            break

        applied = manager.apply_move(move)
        if not applied:
            print(f"Failed to apply move: {move}")
            break

        print(f"Step {step + 1}: Applied move: slide tile {move.tile} {move.direction}")
        print(manager.current_state)
        print()

        step += 1

    if manager.is_solved():
        print(f"Puzzle solved in {step} moves!")
    else:
        print("Puzzle not solved.")


if __name__ == "__main__":
    main()
