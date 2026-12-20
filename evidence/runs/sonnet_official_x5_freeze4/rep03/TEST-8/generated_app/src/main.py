from src.puzzle_state import PuzzleState
from src.solver import solve_puzzle
from src.persistence import init_database, persist_solution
from src.display import display_state, display_solution
from src.config import load_config

def main():
    print("Wolf, Goat, and Cabbage Puzzle Solver")
    print("=" * 60)
    print()
    
    config = load_config()
    
    print(f"Configuration:")
    print(f"  Reasoning System URL: {config.reasoning_system_url}")
    print(f"  Max Iterations: {config.max_iterations}")
    print(f"  Database Path: {config.database_path}")
    print()
    
    init_database(config.database_path)
    
    initial_state = PuzzleState(
        left_bank={'farmer', 'wolf', 'goat', 'cabbage'},
        right_bank=set(),
        boat_position='left'
    )
    
    print("Initial State:")
    display_state(initial_state)
    
    print("Solving puzzle...")
    print()
    
    solution = solve_puzzle(
        initial_state=initial_state,
        reasoning_url=config.reasoning_system_url,
        max_iterations=config.max_iterations
    )
    
    display_solution(solution)
    
    solution_id = persist_solution(config.database_path, solution)
    print(f"Solution saved to database with ID: {solution_id}")
    print()

if __name__ == '__main__':
    main()
