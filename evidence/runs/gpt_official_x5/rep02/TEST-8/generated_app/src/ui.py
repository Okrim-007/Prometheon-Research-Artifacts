from puzzle_state import PuzzleState
from move import Move

def display_state(state: PuzzleState) -> None:
    print(f"Left bank: {sorted(state.left_bank)}")
    print(f"Right bank: {sorted(state.right_bank)}")
    print(f"Boat is on the {state.boat_position} bank.")
    print()

def display_move(move: Move) -> None:
    if move.item == '':
        print(f"Boat moves empty from {move.source_bank} to {move.destination_bank}.")
    else:
        print(f"Boat moves {move.item} from {move.source_bank} to {move.destination_bank}.")
    print()
