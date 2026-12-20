"""Console output formatting and user presentation."""
from typing import List
from src.puzzle_state import PuzzleState, Move


def display_state(state: PuzzleState, title: str = "Puzzle State") -> None:
    """Display a puzzle state to the console."""
    print(f"\n{'=' * 50}")
    print(f"{title}")
    print(f"{'=' * 50}")
    
    for row in state.grid:
        print(' '.join(f"{cell:3}" for cell in row))
    
    if state.moves:
        print(f"\nMoves taken: {len(state.moves)}")
    
    if state.metadata:
        print(f"\nMetadata:")
        for key, value in state.metadata.items():
            print(f"  {key}: {value}")
    
    print(f"{'=' * 50}\n")


def display_solution(moves: List[Move], reasoning: str = "") -> None:
    """Display a solution to the console."""
    print(f"\n{'=' * 50}")
    print("Solution Found")
    print(f"{'=' * 50}")
    
    if reasoning:
        print(f"\nReasoning:\n{reasoning}\n")
    
    print(f"Total moves: {len(moves)}\n")
    
    for i, move in enumerate(moves, 1):
        print(f"Move {i}: {move.from_pos} -> {move.to_pos}")
        if move.description:
            print(f"  {move.description}")
    
    print(f"\n{'=' * 50}\n")


def display_error(error_message: str, error_type: str = "Error") -> None:
    """Display an error message to the console."""
    print(f"\n{'!' * 50}")
    print(f"{error_type}")
    print(f"{'!' * 50}")
    print(f"\n{error_message}\n")
    print(f"{'!' * 50}\n")


def display_validation_result(is_valid: bool, message: str) -> None:
    """Display validation result to the console."""
    if is_valid:
        print(f"\n✓ Validation passed: {message}")
    else:
        print(f"\n✗ Validation failed: {message}")
