from src.puzzle_state import PuzzleState
from typing import List

def format_state(state: PuzzleState) -> str:
    return f"Left: {sorted(state.left_bank)} | Right: {sorted(state.right_bank)} | Boat: {state.boat_location}"

def format_move(move: str) -> str:
    return f"Move: {move}"

def present_results(initial_state: PuzzleState, solution_state: PuzzleState, states_visited: int):
    print("\n" + "="*60)
    print("WOLF, GOAT, AND CABBAGE PUZZLE SOLVER")
    print("="*60)
    
    print("\nINITIAL STATE:")
    print(f"  {format_state(initial_state)}")
    
    print("\nSOLUTION MOVES:")
    for i, move in enumerate(solution_state.moves, 1):
        print(f"  {i}. {format_move(move)}")
    
    print("\nFINAL STATE:")
    print(f"  {format_state(solution_state)}")
    
    print("\nSTATISTICS:")
    print(f"  Total moves: {len(solution_state.moves)}")
    print(f"  States visited: {states_visited}")
    print(f"  Solution hash: {solution_state.state_hash()}")
    
    print("\n" + "="*60)
