"""Application entry point and CLI orchestration."""
import sys
from src.puzzle_state import PuzzleState
from src.solver import solve_puzzle
from src.persistence import init_database, save_puzzle_state, save_solution
from src.display import (
    display_state,
    display_solution,
    display_error,
    display_success,
    display_info
)
from src.config import get_config


def create_sample_puzzle() -> PuzzleState:
    """Create a sample 3x3 sliding puzzle."""
    return PuzzleState(
        grid=[
            [1, 2, 3],
            [4, 0, 5],
            [7, 8, 6]
        ],
        rows=3,
        cols=3,
        puzzle_type="sliding_puzzle"
    )


def main() -> int:
    """Main application entry point."""
    try:
        # Load configuration
        config = get_config()
        display_info(f"Using reasoner endpoint: {config.reasoner_endpoint}")
        display_info(f"Using database: {config.database_path}")
        
        # Initialize database
        init_database(config.database_path)
        display_success("Database initialized")
        
        # Create or load puzzle
        puzzle = create_sample_puzzle()
        display_info("Created sample puzzle")
        display_state(puzzle)
        
        # Save puzzle state
        puzzle_id = save_puzzle_state(config.database_path, puzzle)
        display_success(f"Saved puzzle state with ID: {puzzle_id}")
        
        # Solve puzzle
        display_info("Querying external reasoner for solution...")
        success, moves, reasoning, error = solve_puzzle(
            puzzle,
            config.reasoner_endpoint,
            config.timeout_seconds
        )
        
        if not success:
            display_error(f"Failed to solve puzzle: {error}")
            # Save failed attempt
            save_solution(
                config.database_path,
                puzzle_id,
                moves,
                reasoning,
                is_valid=False
            )
            return 1
        
        # Display solution
        display_success("Puzzle solved successfully!")
        display_solution(moves, reasoning)
        
        # Save solution
        solution_id = save_solution(
            config.database_path,
            puzzle_id,
            moves,
            reasoning,
            is_valid=True
        )
        display_success(f"Saved solution with ID: {solution_id}")
        
        return 0
    
    except KeyboardInterrupt:
        display_info("Operation cancelled by user")
        return 130
    
    except Exception as e:
        display_error(f"Unexpected error: {str(e)}")
        import traceback
        traceback.print_exc()
        return 1


if __name__ == "__main__":
    sys.exit(main())
