from src.puzzle import PuzzleState, Move, Solution, Side

def display_state(state: PuzzleState):
    """Display a puzzle state."""
    print("\n" + "="*50)
    print(f"Boat position: {state.boat_side.value.upper()}")
    print("="*50)
    
    print("\nLEFT SIDE:")
    if state.left_side:
        for entity in sorted(state.left_side, key=lambda e: e.name):
            print(f"  - {entity.name} ({entity.entity_type})")
    else:
        print("  (empty)")
    
    print("\nRIGHT SIDE:")
    if state.right_side:
        for entity in sorted(state.right_side, key=lambda e: e.name):
            print(f"  - {entity.name} ({entity.entity_type})")
    else:
        print("  (empty)")
    
    print("\n" + "="*50)

def display_move(move: Move, step_number: int):
    """Display a move."""
    entities_str = ', '.join(sorted([e.name for e in move.entities_moved]))
    print(f"\nStep {step_number}: Move {entities_str} from {move.from_side.value} to {move.to_side.value}")

def display_solution(solution: Solution):
    """Display complete solution."""
    print("\n" + "#"*50)
    print("SOLUTION FOUND!")
    print(f"Total steps: {solution.step_count}")
    print("#"*50)
    
    if solution.states:
        display_state(solution.states[0])
    
    for i, move in enumerate(solution.moves, 1):
        display_move(move, i)
        if i < len(solution.states):
            display_state(solution.states[i])
    
    print("\n" + "#"*50)
    print("PUZZLE SOLVED!")
    print("#"*50 + "\n")

def prompt_user(message: str) -> str:
    """Prompt user for input."""
    return input(f"\n{message}: ").strip()
