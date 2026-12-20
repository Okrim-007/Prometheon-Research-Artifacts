import sys
from typing import List
from src.models import Solution, PuzzleState, Entity
from src.solver import solve_puzzle
from src.persistence import get_solution_history


def format_state(state: PuzzleState) -> str:
    """Format a puzzle state for display."""
    left_entities = [e.value for e in state.left_bank]
    right_entities = [e.value for e in state.right_bank]
    boat_pos = "<BOAT>" if state.boat_position.value == "left" else "      "
    boat_pos_right = "<BOAT>" if state.boat_position.value == "right" else "      "
    
    return f"Left: {', '.join(left_entities):30} {boat_pos} | {boat_pos_right} Right: {', '.join(right_entities)}"


def display_solution(solution: Solution) -> None:
    """Display the solution steps in a readable format."""
    print("\n" + "="*80)
    print("RIVER CROSSING PUZZLE SOLUTION")
    print("="*80 + "\n")
    
    if not solution.success:
        print("❌ Failed to find a solution.\n")
        return
    
    print("✓ Solution found!\n")
    print(f"Total moves: {len(solution.moves)}\n")
    
    print("Initial state:")
    print(format_state(solution.states[0]))
    print()
    
    for i, move in enumerate(solution.moves):
        print(f"Move {i+1}: {move}")
        print(format_state(solution.states[i+1]))
        print()
    
    print("="*80)
    print("All entities successfully crossed to the right bank!")
    print("="*80 + "\n")


def main() -> int:
    """Main CLI entry point."""
    if len(sys.argv) > 1 and sys.argv[1] == "--history":
        print("\nSolution History:")
        print("="*80)
        history = get_solution_history()
        if not history:
            print("No solutions found in database.\n")
        else:
            for record in history:
                status = "SUCCESS" if record['success'] else "FAILED"
                print(f"ID: {record['id']} | {record['timestamp']} | {status} | Moves: {record['move_count']}")
        print()
        return 0
    
    print("\nSolving River Crossing Puzzle...\n")
    solution = solve_puzzle()
    display_solution(solution)
    
    return 0 if solution.success else 1
