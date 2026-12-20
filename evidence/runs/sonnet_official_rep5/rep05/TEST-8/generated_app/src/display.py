"""Formats and displays puzzle states and solution paths to command line."""

from typing import List, Tuple
from src.puzzle_state import PuzzleState, Move, Entity, Bank


def display_state(state: PuzzleState, step_number: int = None) -> None:
    """Displays a single puzzle state."""
    header = f"\n--- Step {step_number} ---" if step_number is not None else "\n--- Current State ---"
    print(header)
    
    left_entities = sorted([e.value for e in state.left_bank if e != Entity.FARMER])
    right_entities = sorted([e.value for e in state.right_bank if e != Entity.FARMER])
    
    left_str = ", ".join(left_entities) if left_entities else "(empty)"
    right_str = ", ".join(right_entities) if right_entities else "(empty)"
    
    farmer_left = "[FARMER]" if state.farmer_position == Bank.LEFT else ""
    farmer_right = "[FARMER]" if state.farmer_position == Bank.RIGHT else ""
    
    print(f"Left bank:  {left_str} {farmer_left}")
    print(f"Right bank: {right_str} {farmer_right}")


def display_solution(solution_path: List[Tuple[Move, PuzzleState]]) -> None:
    """Displays the complete solution path."""
    print("\n" + "="*60)
    print("SOLUTION FOUND!")
    print("="*60)
    
    for i, (move, state) in enumerate(solution_path):
        if i == 0:
            print(f"\nInitial state:")
        else:
            print(f"\nMove {i}: {move}")
        display_state(state)
    
    print(f"\n{'='*60}")
    print(f"Solution completed in {len(solution_path) - 1} moves")
    print("="*60 + "\n")


def display_error(message: str) -> None:
    """Displays an error message."""
    print(f"\n[ERROR] {message}\n")
