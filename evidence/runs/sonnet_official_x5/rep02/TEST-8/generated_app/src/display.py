from src.puzzle_state import PuzzleState, Move
from src.solver import SolutionPath

def display_state(state: PuzzleState):
    left_entities = sorted(list(state.left_bank))
    right_entities = sorted(list(state.right_bank))
    
    print(f"\nLeft Bank: {', '.join(left_entities) if left_entities else '(empty)'}")
    print(f"Right Bank: {', '.join(right_entities) if right_entities else '(empty)'}")
    print(f"Boat Position: {state.boat_position}")

def display_move(move: Move, step: int):
    print(f"\nStep {step}: {move}")

def display_solution(solution: SolutionPath):
    print("\n" + "="*60)
    print("SOLUTION PATH")
    print("="*60)
    
    print("\nInitial State:")
    display_state(solution.states[0])
    
    for i, move in enumerate(solution.moves):
        display_move(move, i + 1)
        display_state(solution.states[i + 1])
    
    print("\n" + "="*60)
    if solution.success:
        print(f"SUCCESS! Solved in {solution.iterations} iterations.")
    else:
        print(f"FAILED after {solution.iterations} iterations.")
    print("="*60 + "\n")