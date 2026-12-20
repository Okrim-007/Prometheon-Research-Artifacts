import sys
from src.config import INITIAL_CONFIG, ENTITY_TYPES
from src.puzzle import PuzzleState, Entity, Side, validate_state
from src.persistence import PersistenceLayer, init_database
from src.solver import PuzzleSolver
from src.ui import display_state, display_solution, prompt_user

def create_initial_state() -> PuzzleState:
    """Create the initial puzzle state (river crossing problem)."""
    farmer = Entity('farmer', 'farmer')
    fox = Entity('fox', 'fox')
    goose = Entity('goose', 'goose')
    grain = Entity('grain', 'grain')
    
    initial_left = frozenset([farmer, fox, goose, grain])
    initial_right = frozenset()
    
    return PuzzleState(
        left_side=initial_left,
        right_side=initial_right,
        boat_side=Side.LEFT
    )

def goal_check(state: PuzzleState) -> bool:
    """Check if state is the goal state."""
    return len(state.left_side) == 0 and len(state.right_side) == 4

def main():
    """Main application entry point."""
    print("\n" + "*"*50)
    print("PUZZLE SOLVER - River Crossing Problem")
    print("*"*50)
    
    # Initialize database
    try:
        init_database()
    except Exception as e:
        print(f"Database initialization warning: {e}")
    
    # Create initial state
    initial_state = create_initial_state()
    
    print("\nInitial puzzle state:")
    display_state(initial_state)
    
    print("\nSolving puzzle using BFS...")
    
    # Solve puzzle
    solver = PuzzleSolver()
    solution = solver.find_solution(initial_state, goal_check)
    
    if solution:
        display_solution(solution)
        
        # Save to database
        try:
            persistence = PersistenceLayer()
            persistence.connect()
            persistence.init_database()
            
            initial_id = persistence.save_state(initial_state)
            goal_state = solution.states[-1] if solution.states else initial_state
            goal_id = persistence.save_state(goal_state)
            persistence.save_solution(solution, initial_id, goal_id)
            
            persistence.close()
            print("Solution saved to database.")
        except Exception as e:
            print(f"Database save warning: {e}")
    else:
        print("\nNo solution found!")
        return 1
    
    return 0

if __name__ == '__main__':
    sys.exit(main())
