from src.entities import PuzzleState, Move
from typing import List


def display_puzzle_state(state: PuzzleState) -> None:
    print("Current Puzzle State:")
    for row in state.board:
        print(' '.join(cell if cell is not None else '.' for cell in row))
    print()


def display_valid_moves(moves: List[Move]) -> None:
    print("Valid Moves:")
    for idx, move in enumerate(moves, start=1):
        desc = move.description or f"{move.from_pos} -> {move.to_pos}"
        print(f"{idx}. {desc}")
    print()


def get_user_move_selection(moves: List[Move]) -> Move:
    while True:
        try:
            choice = input(f"Select a move (1-{len(moves)}): ")
            idx = int(choice)
            if 1 <= idx <= len(moves):
                return moves[idx - 1]
            else:
                print(f"Please enter a number between 1 and {len(moves)}.")
        except ValueError:
            print("Invalid input. Please enter a number.")


def display_success_message() -> None:
    print("Congratulations! You have solved the puzzle.")
