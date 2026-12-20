from src.database import init_database
from src.puzzle_state import INITIAL_STATE, GOAL_STATE
from src.solver import solve_puzzle
from src.validator import validate_solution
from src.presenter import present_results

def main():
    db = init_database()
    
    print("Starting puzzle solver...")
    print(f"Initial state: {INITIAL_STATE}")
    print(f"Goal state: {GOAL_STATE}")
    
    solution = solve_puzzle(INITIAL_STATE, GOAL_STATE, db)
    
    if solution:
        print(f"\nSolution found with {len(solution.moves)} moves!")
        
        is_valid = validate_solution(INITIAL_STATE, solution.moves, GOAL_STATE)
        print(f"Solution valid: {is_valid}")
        
        if is_valid:
            db.insert_solution(INITIAL_STATE.state_hash(), GOAL_STATE.state_hash(), len(solution.moves), True)
            present_results(INITIAL_STATE, solution, 0)
        else:
            print("ERROR: Solution validation failed!")
    else:
        print("\nNo solution found!")

if __name__ == '__main__':
    main()
