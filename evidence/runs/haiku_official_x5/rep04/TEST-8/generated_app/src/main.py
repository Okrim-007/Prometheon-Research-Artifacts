import sys
from src.config import DB_PATH, INITIAL_CONFIG
from src.puzzle import PuzzleState, Side
from src.persistence import PersistenceLayer, init_database
from src.solver import find_solution
from src.ui import display_welcome, display_solution, display_step_by_step, prompt_user

def create_initial_state() -> PuzzleState:
    return PuzzleState(
        state_id=0,
        left_side={'farmer', 'fox', 'goose', 'grain'},
        right_side=set(),
        boat_location=Side.LEFT,
        parent_state_id=-1,
        move_description='Initial state'
    )

def is_goal_state(state: PuzzleState) -> bool:
    return (len(state.right_side) == 4 and 
            state.boat_location == Side.RIGHT and
            state.left_side == set())

def main():
    display_welcome()
    
    try:
        init_database(DB_PATH)
        print("\nDatabase initialized.")
    except Exception as e:
        print(f"Error initializing database: {e}")
        return
    
    initial_state = create_initial_state()
    print("\nStarting puzzle solver...")
    print(f"Initial state: {initial_state.left_side} on left, {initial_state.right_side} on right")
    print(f"Goal: All entities on right side")
    
    print("\nSearching for solution using BFS...")
    solution = find_solution(initial_state, is_goal_state)
    
    if solution:
        display_solution(solution)
        
        show_steps = prompt_user("\nWould you like to see the step-by-step solution? (yes/no)").lower()
        if show_steps in ['yes', 'y']:
            display_step_by_step(solution)
        
        try:
            persistence = PersistenceLayer(DB_PATH)
            persistence.connect()
            
            for state in solution.states:
                persistence.save_state(state)
            
            solution_id = persistence.save_solution(solution)
            persistence.close()
            
            print(f"\nSolution saved to database with ID: {solution_id}")
        except Exception as e:
            print(f"Error saving solution: {e}")
    else:
        print("\nNo solution found!")

if __name__ == '__main__':
    main()
