"""Application entry point and CLI orchestration."""
import sys
from src.puzzle_state import PuzzleState
from src.puzzle_solver import solve_puzzle
from src.database import init_database


def main():
    """Main entry point for the puzzle solver application."""
    print("River Crossing Puzzle Solver")
    print("=" * 40)
    
    # Initialize database
    init_database()
    print("Database initialized.")
    
    # Define initial state: all entities on the left bank
    initial_state = PuzzleState(
        farmer="left",
        wolf="left",
        goat="left",
        cabbage="left"
    )
    
    print("\nInitial state:")
    print(f"  Farmer: {initial_state.farmer}")
    print(f"  Wolf: {initial_state.wolf}")
    print(f"  Goat: {initial_state.goat}")
    print(f"  Cabbage: {initial_state.cabbage}")
    print("\nGoal: Move all entities to the right bank.\n")
    
    # Determine if we should use the external reasoner
    use_reasoner = True
    if len(sys.argv) > 1 and sys.argv[1] == "--no-reasoner":
        use_reasoner = False
        print("Running without external reasoner (simple heuristic mode).\n")
    else:
        print("Running with external reasoner.\n")
    
    # Solve the puzzle
    print("Solving...\n")
    solution = solve_puzzle(initial_state, use_reasoner=use_reasoner)
    
    # Display results
    print("=" * 40)
    if solution.success:
        print(f"SUCCESS! Solved in {solution.iterations} iterations.\n")
        print("Solution steps:")
        for i, (state_before, move, state_after) in enumerate(solution.moves, 1):
            print(f"\nStep {i}: {move}")
            print(f"  Result: Farmer={state_after.farmer}, Wolf={state_after.wolf}, "
                  f"Goat={state_after.goat}, Cabbage={state_after.cabbage}")
    else:
        print(f"FAILED: {solution.message}")
        print(f"Iterations: {solution.iterations}")
        if solution.moves:
            print("\nMoves attempted:")
            for i, (state_before, move, state_after) in enumerate(solution.moves, 1):
                print(f"  {i}. {move}")
    
    print("\n" + "=" * 40)
    print("Results saved to database.")
    return 0 if solution.success else 1


if __name__ == "__main__":
    sys.exit(main())
