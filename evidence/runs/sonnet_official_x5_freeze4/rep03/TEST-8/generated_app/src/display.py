from src.puzzle_state import PuzzleState, Move
from src.solver import SolutionPath

def display_state(state: PuzzleState):
    left_entities = ', '.join(sorted(state.left_bank)) if state.left_bank else 'empty'
    right_entities = ', '.join(sorted(state.right_bank)) if state.right_bank else 'empty'
    boat_indicator = '<BOAT>' if state.boat_position == 'left' else ''
    boat_indicator_right = '<BOAT>' if state.boat_position == 'right' else ''
    
    print(f"Left Bank {boat_indicator}: [{left_entities}]")
    print(f"Right Bank {boat_indicator_right}: [{right_entities}]")
    print()

def display_move(move: Move, move_number: int):
    passenger_str = move.passenger if move.passenger else 'alone'
    print(f"Move {move_number}: Farmer crosses from {move.from_bank} to {move.to_bank} with {passenger_str}")

def display_solution(solution: SolutionPath):
    print("=" * 60)
    print("SOLUTION PATH")
    print("=" * 60)
    print()
    
    if not solution.moves:
        print("No moves were made.")
    else:
        for i, move in enumerate(solution.moves, 1):
            display_move(move, i)
    
    print()
    print("Final State:")
    display_state(solution.final_state)
    
    if solution.success:
        print("SUCCESS: Puzzle solved!")
    else:
        print("FAILURE: Puzzle not solved.")
    
    print("=" * 60)
