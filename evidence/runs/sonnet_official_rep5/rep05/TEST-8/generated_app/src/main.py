"""Application entry point and orchestration of puzzle solving flow."""

import sys
from src.puzzle_state import PuzzleState, Entity, Bank
from src.solver import solve_puzzle
from src.reasoning_client import ReasoningClient
from src.persistence import PersistenceManager
from src.display import display_state, display_solution, display_error


def create_initial_state() -> PuzzleState:
    """Creates the initial puzzle state with all entities on the left bank."""
    return PuzzleState(
        left_bank=frozenset([Entity.FARMER, Entity.WOLF, Entity.GOAT, Entity.CABBAGE]),
        right_bank=frozenset(),
        farmer_position=Bank.LEFT
    )


def main() -> int:
    """Main application entry point."""
    print("\n" + "="*60)
    print("Wolf-Goat-Cabbage Puzzle Solver")
    print("="*60)
    
    # Create initial state
    initial_state = create_initial_state()
    print("\nInitial puzzle state:")
    display_state(initial_state)
    
    # Initialize components
    try:
        reasoning_client = ReasoningClient()
        persistence = PersistenceManager()
    except Exception as e:
        display_error(f"Failed to initialize components: {e}")
        return 1
    
    # Solve puzzle
    print("\nSolving puzzle...\n")
    try:
        solution = solve_puzzle(initial_state, reasoning_client, persistence)
    except Exception as e:
        display_error(f"Error during puzzle solving: {e}")
        return 1
    
    # Display results
    if solution:
        display_solution(solution)
        
        # Save solution to database
        try:
            solution_id = persistence.save_solution(solution)
            print(f"Solution saved to database with ID: {solution_id}\n")
        except Exception as e:
            display_error(f"Failed to save solution: {e}")
            return 1
        
        return 0
    else:
        display_error("No solution found within move limit")
        return 1


if __name__ == "__main__":
    sys.exit(main())
