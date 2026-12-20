"""Application entry point and CLI orchestration."""
import sys
from src.puzzle_state import PuzzleState
from src.puzzle_solver import solve_puzzle
from src.database import init_database, load_solution_history


def create_sample_puzzle() -> PuzzleState:
    """Create a sample puzzle for demonstration."""
    board = (
        ('A', 'B', 'C'),
        ('D', '', 'E'),
        ('F', 'G', 'H')
    )
    return PuzzleState(board=board, move_count=0)


def display_solution(solution):
    """Display solution results."""
    print("\n" + "="*60)
    print("PUZZLE SOLUTION")
    print("="*60)
    
    print("\nInitial State:")
    print(solution.initial_state)
    
    print(f"\nMoves taken: {len(solution.moves)}")
    print(f"Success: {solution.success}")
    print(f"Iterations: {solution.iterations}")
    
    if solution.moves:
        print("\nMove sequence:")
        for i, move in enumerate(solution.moves, 1):
            print(f"  {i}. {move}")
    
    print("\nFinal State:")
    print(solution.final_state)
    
    if solution.reasoning_trace:
        print("\nReasoning Trace:")
        for trace in solution.reasoning_trace[:5]:  # Show first 5
            print(f"  - {trace}")
        if len(solution.reasoning_trace) > 5:
            print(f"  ... and {len(solution.reasoning_trace) - 5} more")
    
    print("\n" + "="*60)


def show_history():
    """Display solution history."""
    history = load_solution_history(limit=5)
    
    print("\n" + "="*60)
    print("RECENT SOLUTIONS")
    print("="*60)
    
    if not history:
        print("No solutions in history.")
        return
    
    for record in history:
        print(f"\nID: {record['id']}")
        print(f"Timestamp: {record['timestamp']}")
        print(f"Moves: {record['move_count']}")
        print(f"Success: {'Yes' if record['success'] else 'No'}")
    
    print("\n" + "="*60)


def main():
    """Main entry point."""
    print("Puzzle Solver with External Reasoner")
    print("Initializing database...")
    init_database()
    
    if len(sys.argv) > 1 and sys.argv[1] == "history":
        show_history()
        return
    
    print("Creating sample puzzle...")
    puzzle = create_sample_puzzle()
    
    print("\nStarting puzzle:")
    print(puzzle)
    
    print("\nSolving puzzle...")
    solution = solve_puzzle(puzzle)
    
    display_solution(solution)
    
    print("\nRun 'python -m src.main history' to view solution history.")


if __name__ == "__main__":
    main()
