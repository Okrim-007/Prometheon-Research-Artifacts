from typing import List
from src.models import PuzzleState, Move, Entity, Bank


def initialize_puzzle() -> PuzzleState:
    """Initialize the puzzle with all entities on the left bank."""
    return PuzzleState(
        left_bank=[Entity.FARMER, Entity.WOLF, Entity.GOAT, Entity.CABBAGE],
        right_bank=[],
        boat_position=Bank.LEFT,
        move_count=0
    )


def generate_valid_moves(state: PuzzleState) -> List[Move]:
    """Generate all possible moves from the current state."""
    moves = []
    current_bank = state.left_bank if state.boat_position == Bank.LEFT else state.right_bank
    from_bank = state.boat_position
    to_bank = Bank.RIGHT if from_bank == Bank.LEFT else Bank.LEFT

    # Farmer must be on the current bank to move
    if Entity.FARMER not in current_bank:
        return moves

    # Farmer can travel alone
    moves.append(Move(passenger=None, from_bank=from_bank, to_bank=to_bank))

    # Farmer can take one passenger
    for entity in current_bank:
        if entity != Entity.FARMER:
            moves.append(Move(passenger=entity, from_bank=from_bank, to_bank=to_bank))

    return moves


def apply_move(state: PuzzleState, move: Move) -> PuzzleState:
    """Apply a move to the state and return the new state."""
    new_state = state.copy()
    
    if move.from_bank == Bank.LEFT:
        source = new_state.left_bank
        dest = new_state.right_bank
    else:
        source = new_state.right_bank
        dest = new_state.left_bank

    # Move farmer
    source.remove(Entity.FARMER)
    dest.append(Entity.FARMER)

    # Move passenger if present
    if move.passenger:
        source.remove(move.passenger)
        dest.append(move.passenger)

    # Update boat position
    new_state.boat_position = move.to_bank
    new_state.move_count += 1

    return new_state


def validate_state_safety(state: PuzzleState) -> bool:
    """Check if the state violates safety constraints."""
    # Check left bank
    if Entity.FARMER not in state.left_bank:
        if Entity.WOLF in state.left_bank and Entity.GOAT in state.left_bank:
            return False
        if Entity.GOAT in state.left_bank and Entity.CABBAGE in state.left_bank:
            return False

    # Check right bank
    if Entity.FARMER not in state.right_bank:
        if Entity.WOLF in state.right_bank and Entity.GOAT in state.right_bank:
            return False
        if Entity.GOAT in state.right_bank and Entity.CABBAGE in state.right_bank:
            return False

    return True


def is_goal_state(state: PuzzleState) -> bool:
    """Check if all entities are on the right bank."""
    return len(state.right_bank) == 4 and Entity.FARMER in state.right_bank
