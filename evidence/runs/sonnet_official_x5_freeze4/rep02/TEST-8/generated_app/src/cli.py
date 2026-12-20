import argparse
import sys
from pathlib import Path

from src.models import PuzzleState, Solution
from src.solver import PuzzleSolver
from src.database import DatabaseManager, init_database, get_solution_history
from src.config import load_config, Config


def parse_arguments() -> argparse.Namespace:
    """Parse command-line arguments."""
    parser = argparse.ArgumentParser(
        description='Wolf-Goat-Cabbage Puzzle Solver with LLM Reasoning'
    )
    parser.add_argument(
        '--db-path',
        type=Path,
        help='Path to SQLite database file'
    )
    parser.add_argument(
        '--api-endpoint',
        type=str,
        help='Reasoner API endpoint URL'
    )
    parser.add_argument(
        '--max-iterations',
        type=int,
        help='Maximum solver iterations'
    )
    parser.add_argument(
        '--history',
        action='store_true',
        help='Display solution history and exit'
    )
    parser.add_argument(
        '--init-db',
        action='store_true',
        help='Initialize database and exit'
    )
    
    return parser.parse_args()


def display_solution(solution: Solution):
    """Display solution in human-readable format."""
    print("\n" + "="*60)
    print("PUZZLE SOLUTION")
    print("="*60)
    print(f"Success: {solution.success}")
    print(f"Total moves: {solution.total_moves}")
    print(f"Timestamp: {solution.timestamp.isoformat()}")
    
    if solution.initial_state:
        print(f"\nInitial state:")
        print(f"  Left: {sorted(solution.initial_state.left_bank)}")
        print(f"  Right: {sorted(solution.initial_state.right_bank)}")
        print(f"  Boat: {solution.initial_state.boat_position}")
    
    if solution.moves:
        print(f"\nMoves:")
        for move in solution.moves:
            items = sorted(move.items_moved) if move.items_moved else ['boat only']
            print(f"  {move.move_number}. Move {items}")
            print(f"     -> Left: {sorted(move.to_state.left_bank)}")
            print(f"     -> Right: {sorted(move.to_state.right_bank)}")
            print(f"     -> Boat: {move.to_state.boat_position}")
    
    if solution.final_state:
        print(f"\nFinal state:")
        print(f"  Left: {sorted(solution.final_state.left_bank)}")
        print(f"  Right: {sorted(solution.final_state.right_bank)}")
        print(f"  Boat: {solution.final_state.boat_position}")
    
    print("="*60 + "\n")


def display_history(db_manager: DatabaseManager):
    """Display solution history."""
    history = get_solution_history(db_manager, limit=10)
    
    print("\n" + "="*60)
    print("SOLUTION HISTORY (Last 10)")
    print("="*60)
    
    if not history:
        print("No solutions found in database.")
    else:
        for record in history:
            success_str = "SUCCESS" if record['success'] else "FAILED"
            print(f"\nID: {record['solution_id']} | {record['timestamp']} | {success_str}")
            print(f"  Moves: {record['total_moves']}")
            print(f"  Initial: {record['initial_state']}")
            print(f"  Final: {record['final_state']}")
    
    print("="*60 + "\n")


def main():
    """Main entry point."""
    args = parse_arguments()
    config = load_config()
    
    # Override config with command-line arguments
    if args.db_path:
        config.database_path = args.db_path
    if args.api_endpoint:
        config.reasoner_api_endpoint = args.api_endpoint
    if args.max_iterations:
        config.max_iterations = args.max_iterations
    
    # Initialize database if requested
    if args.init_db:
        print(f"Initializing database at {config.database_path}...")
        init_database(config.database_path)
        print("Database initialized successfully.")
        return 0
    
    # Ensure database exists
    if not config.database_path.exists():
        print(f"Initializing database at {config.database_path}...")
        init_database(config.database_path)
    
    # Display history if requested
    if args.history:
        with DatabaseManager(config.database_path) as db_manager:
            display_history(db_manager)
        return 0
    
    # Solve puzzle
    print("Starting puzzle solver...")
    print(f"Database: {config.database_path}")
    print(f"API Endpoint: {config.reasoner_api_endpoint}")
    print(f"Max Iterations: {config.max_iterations}")
    
    initial_state = PuzzleState(
        left_bank=frozenset(['wolf', 'goat', 'cabbage']),
        right_bank=frozenset(),
        boat_position='left'
    )
    
    with DatabaseManager(config.database_path) as db_manager:
        solver = PuzzleSolver(config, db_manager)
        solution = solver.solve_puzzle(initial_state)
        display_solution(solution)
    
    return 0 if solution.success else 1


if __name__ == '__main__':
    sys.exit(main())
