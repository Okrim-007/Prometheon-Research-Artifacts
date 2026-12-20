from src.puzzle import PuzzleState, Move, Solution, Side
from typing import Optional

def display_state(state: PuzzleState):
    print(f"\n--- State {state.state_id} ---")
    print(f"Left side:  {sorted(list(state.left_side)) if state.left_side else '(empty)'}")
    print(f"Right side: {sorted(list(state.right_side)) if state.right_side else '(empty)'}")
    print(f"Boat location: {state.boat_location.value}")
    if state.move_description:
        print(f"Move: {state.move_description}")

def display_move(move: Move):
    print(f"\nMove from state {move.from_state_id} to state {move.to_state_id}")
    print(f"Description: {move.description}")
    if move.entities_moved:
        print(f"Entities moved: {', '.join(move.entities_moved)}")

def display_solution(solution: Solution):
    print(f"\n{'='*50}")
    print(f"SOLUTION FOUND")
    print(f"{'='*50}")
    print(f"Initial state: {solution.initial_state_id}")
    print(f"Goal state: {solution.goal_state_id}")
    print(f"Number of moves: {len(solution.moves)}")
    print(f"\nMove sequence:")
    
    for idx, move in enumerate(solution.moves, 1):
        print(f"\n{idx}. {move.description}")
    
    print(f"\n{'='*50}")

def prompt_user(message: str) -> str:
    return input(f"\n{message}: ").strip()

def display_welcome():
    print("\n" + "="*50)
    print("PUZZLE SOLVER - River Crossing Problem")
    print("="*50)
    print("\nGoal: Move farmer, fox, goose, and grain across the river")
    print("Constraints:")
    print("  - Fox and goose cannot be alone without farmer")
    print("  - Goose and grain cannot be alone without farmer")
    print("  - Boat can carry at most 2 entities including farmer")
    print("\n" + "="*50)

def display_step_by_step(solution: Solution):
    print(f"\n{'='*50}")
    print("STEP-BY-STEP SOLUTION")
    print(f"{'='*50}")
    
    if solution.states:
        display_state(solution.states[0])
        
        for idx, move in enumerate(solution.moves, 1):
            input(f"\nPress Enter to see move {idx}...")
            print(f"\n>>> {move.description}")
            if idx < len(solution.states):
                display_state(solution.states[idx])
    
    print(f"\n{'='*50}")
    print("SOLUTION COMPLETE!")
    print(f"{'='*50}")
