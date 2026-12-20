"""Console output formatting and user presentation."""
from typing import List
from src.puzzle_state import PuzzleState, Move


def display_state(state: PuzzleState) -> None:
    """Display a puzzle state to the console."""
    print(f"\nPuzzle State ({state.puzzle_type}):")
    print("-" * (state.cols * 4 + 1))
    
    for row in state.grid:
        print("|", end="")
        for cell in row:
            if cell == 0:
                print("   |", end="")
            else:
                print(f" {cell:2}|", end="")
        print()
        print("-" * (state.cols * 4 + 1))
    print()


def display_solution(moves: List[Move], reasoning: str = "") -> None:
    """Display a solution to the console."""
    print("\n=== Solution ===")
    
    if reasoning:
        print(f"\nReasoning: {reasoning}\n")
    
    print(f"Number of moves: {len(moves)}\n")
    
    for i, move in enumerate(moves, 1):
        print(f"Move {i}: {move.from_position} -> {move.to_position}")
        if move.description:
            print(f"  {move.description}")
    
    print()


def display_error(error_message: str) -> None:
    """Display an error message to the console."""
    print(f"\n[ERROR] {error_message}\n")


def display_success(message: str) -> None:
    """Display a success message to the console."""
    print(f"\n[SUCCESS] {message}\n")


def display_info(message: str) -> None:
    """Display an info message to the console."""
    print(f"\n[INFO] {message}\n")
