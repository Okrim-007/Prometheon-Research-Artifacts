"""Application entry point and CLI orchestration."""
import sys
import argparse
from src.puzzle_state import PuzzleState
from src.solver import solve_puzzle, validate_solution
from src.persistence import init_database, save_puzzle_state, save_solution, load_solutions
from src.display import display_state, display_solution, display_error, display_validation_result


def create_sample_puzzle() -> PuzzleState:
    """Create a sample sliding puzzle for demonstration."""
    grid = [
        [1, 2, 3],
        [4, 0, 5],
        [6, 7, 8]
    ]
    
    goal_pattern = [
        [1, 2, 3],
        [4, 5, 6],
        [7, 8, 0]
    ]
    
    return PuzzleState(
        grid=grid,
        metadata={
            'goal_pattern': goal_pattern,
            'puzzle_type': 'sliding_puzzle',
            'difficulty': 'easy'
        }
    )


def main():
    """Main application entry point."""
    parser = argparse.ArgumentParser(description='Puzzle Solver with External Reasoner')
    parser.add_argument('--init-db', action='store_true', help='Initialize the database')
    parser.add_argument('--solve', action='store_true', help='Solve a sample puzzle')
    parser.add_argument('--list-solutions', action='store_true', help='List all solutions')
    parser.add_argument('--timeout', type=int, default=60, help='Timeout for reasoner query')
    
    args = parser.parse_args()
    
    if args.init_db:
        print("Initializing database...")
        init_database()
        print("Database initialized successfully.")
        return 0
    
    if args.list_solutions:
        print("Loading solutions from database...")
        solutions = load_solutions()
        
        if not solutions:
            print("No solutions found in database.")
            return 0
        
        for solution_id, moves, reasoning, is_valid, created_at in solutions:
            print(f"\nSolution ID: {solution_id}")
            print(f"Created: {created_at}")
            print(f"Valid: {is_valid}")
            print(f"Moves: {len(moves)}")
            if reasoning:
                print(f"Reasoning: {reasoning[:100]}...")
        
        return 0
    
    if args.solve:
        init_database()
        
        print("Creating sample puzzle...")
        puzzle = create_sample_puzzle()
        display_state(puzzle, "Initial Puzzle State")
        
        puzzle_id = save_puzzle_state(puzzle)
        print(f"Puzzle saved with ID: {puzzle_id}")
        
        print("\nSolving puzzle using external reasoner...")
        print("(Note: This requires a running reasoner service)\n")
        
        success, moves, reasoning = solve_puzzle(puzzle, timeout=args.timeout)
        
        if success and moves:
            display_solution(moves, reasoning)
            
            save_solution(
                puzzle_state_id=puzzle_id,
                moves=moves,
                reasoning=reasoning,
                is_valid=True
            )
            print("Solution saved to database.")
            return 0
        else:
            display_error(reasoning, "Solver Error")
            
            if moves:
                save_solution(
                    puzzle_state_id=puzzle_id,
                    moves=moves,
                    reasoning=reasoning,
                    is_valid=False
                )
            
            return 1
    
    parser.print_help()
    return 0


if __name__ == '__main__':
    sys.exit(main())
