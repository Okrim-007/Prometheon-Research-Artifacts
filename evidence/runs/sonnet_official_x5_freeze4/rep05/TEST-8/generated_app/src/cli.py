"""Command-line interface for user interaction and solution display."""
import sys
from src.models import PuzzleState, Move, Solution
from src.solver import solve_puzzle
from src.persistence import get_solution_history


def display_state(state: PuzzleState) -> None:
    """Display the current puzzle state."""
    print(f"\nMove {state.move_number}:")
    print(f"  Left bank:  {sorted(state.left_bank)}")
    print(f"  Right bank: {sorted(state.right_bank)}")
    print(f"  Boat at: {state.boat_position}")


def display_move(move: Move) -> None:
    """Display a move."""
    items_str = ', '.join(sorted(move.items)) if move.items else 'alone'
    print(f"\n  -> Farmer moves {items_str} from {move.from_bank} to {move.to_bank}")


def display_solution(solution: Solution) -> None:
    """Display the complete solution."""
    print("\n" + "="*60)
    print("PUZZLE SOLUTION")
    print("="*60)
    
    if solution.success:
        print(f"\nSuccess! Solved in {solution.total_moves} moves.\n")
    else:
        print(f"\nFailed to solve. Attempted {solution.total_moves} moves.\n")
    
    # Reconstruct and display the solution path
    from src.puzzle_engine import initialize_puzzle, apply_move
    
    state = initialize_puzzle()
    display_state(state)
    
    for move in solution.moves:
        display_move(move)
        state = apply_move(state, move)
        display_state(state)
    
    print("\n" + "="*60)


def display_history() -> None:
    """Display solution history."""
    print("\n" + "="*60)
    print("SOLUTION HISTORY")
    print("="*60)
    
    history = get_solution_history(limit=5)
    
    if not history:
        print("\nNo solutions found in history.")
        return
    
    for entry in history:
        status = "SUCCESS" if entry['success'] else "FAILED"
        print(f"\n[{entry['timestamp']}] {status}")
        print(f"  Total moves: {entry['total_moves']}")
        print(f"  Final state: Left={entry['final_state']['left_bank']}, Right={entry['final_state']['right_bank']}")
    
    print("\n" + "="*60)


def main() -> None:
    """Main entry point for the CLI."""
    print("\n" + "="*60)
    print("FARMER, WOLF, GOAT, AND CABBAGE PUZZLE SOLVER")
    print("="*60)
    print("\nGoal: Move all items from the left bank to the right bank.")
    print("Rules:")
    print("  - Farmer must be present to move items")
    print("  - Wolf cannot be alone with goat")
    print("  - Goat cannot be alone with cabbage")
    print("  - Farmer can take at most one item per trip")
    
    if len(sys.argv) > 1 and sys.argv[1] == '--history':
        display_history()
        return
    
    print("\nSolving puzzle...")
    solution = solve_puzzle()
    display_solution(solution)
    
    if solution.success:
        print("\nAll items successfully transported!")
    else:
        print("\nUnable to find solution. Check constraints.")


if __name__ == '__main__':
    main()
