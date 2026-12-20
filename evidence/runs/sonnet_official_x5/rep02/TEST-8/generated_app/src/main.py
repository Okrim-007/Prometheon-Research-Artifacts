from src.puzzle_state import PuzzleState
from src.solver import solve_puzzle
from src.persistence import init_database, persist_solution, load_solution_history
from src.display import display_solution, display_state
from src.config import load_config

def main():
    print("Wolf, Goat, and Cabbage Puzzle Solver")
    print("="*60)
    
    config = load_config()
    print(f"\nConfiguration:")
    print(f"  Reasoning System: {config.reasoning_system_url}")
    print(f"  Max Iterations: {config.max_iterations}")
    print(f"  Database: {config.database_path}")
    
    init_database(config.database_path)
    
    initial_state = PuzzleState(
        left_bank={"farmer", "wolf", "goat", "cabbage"},
        right_bank=set(),
        boat_position="left"
    )
    
    print("\nInitial Puzzle State:")
    display_state(initial_state)
    
    print("\nSolving puzzle...")
    solution = solve_puzzle(initial_state, config.reasoning_system_url, config.max_iterations)
    
    display_solution(solution)
    
    persist_solution(config.database_path, solution)
    print("Solution saved to database.")
    
    print("\nRecent Solution History:")
    history = load_solution_history(config.database_path, limit=5)
    for entry in history:
        status = "SUCCESS" if entry["success"] else "FAILED"
        print(f"  ID {entry['solution_id']}: {entry['timestamp']} - {status} ({entry['iterations']} iterations)")

if __name__ == "__main__":
    main()