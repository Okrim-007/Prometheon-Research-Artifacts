from typing import Optional
from puzzle_state import PuzzleState, Move
from reasoning_interface import ReasoningResponse
from persistence import PuzzleHistory, log_move

import sys


class UIError(Exception):
    pass


def display_puzzle(state: PuzzleState) -> None:
    print("Current Puzzle State:")
    for row in state.board:
        print(' '.join(str(x) if x != 0 else '_' for x in row))
    print()


def display_moves(moves: list[Move]) -> None:
    print("Available moves:")
    for i, move in enumerate(moves, 1):
        print(f"{i}: Move tile from {move.from_pos} to {move.to_pos}")
    print()


def prompt_move(moves: list[Move]) -> Optional[Move]:
    if not moves:
        print("No valid moves available.")
        return None
    while True:
        try:
            choice = input(f"Enter move number (1-{len(moves)}) or 'q' to quit: ").strip()
            if choice.lower() == 'q':
                return None
            idx = int(choice)
            if 1 <= idx <= len(moves):
                return moves[idx - 1]
            else:
                print(f"Invalid choice: {choice}. Please enter a number between 1 and {len(moves)}.")
        except ValueError:
            print("Invalid input. Please enter a number or 'q'.")


def display_solution_status(is_solved: bool) -> None:
    if is_solved:
        print("Congratulations! The puzzle is solved.")
    else:
        print("Puzzle is not yet solved.")


def run_cli(state: PuzzleState, history: PuzzleHistory, reasoning_response: ReasoningResponse) -> Optional[Move]:
    display_puzzle(state)
    display_solution_status(reasoning_response.is_solved)
    if reasoning_response.is_solved:
        return None
    display_moves(reasoning_response.valid_moves)
    move = prompt_move(reasoning_response.valid_moves)
    if move:
        log_move(move)
        history.add_move(move)
    return move
