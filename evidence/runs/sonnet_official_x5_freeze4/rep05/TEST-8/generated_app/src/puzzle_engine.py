"""Core puzzle logic including state validation, move generation, and safety constraint checking."""
from typing import List, Set
from src.models import PuzzleState, Move


def initialize_puzzle() -> PuzzleState:
    """Initialize the puzzle with all items on the left bank."""
    return PuzzleState(
        left_bank={'farmer', 'wolf', 'goat', 'cabbage'},
        right_bank=set(),
        boat_position='left',
        move_number=0
    )


def generate_valid_moves(state: PuzzleState) -> List[Move]:
    """Generate all valid moves from the current state."""
    moves = []
    current_bank = state.left_bank if state.boat_position == 'left' else state.right_bank
    target_bank = 'right' if state.boat_position == 'left' else 'left'
    
    # Farmer must be on the current bank to move
    if 'farmer' not in current_bank:
        return moves
    
    # Farmer can move alone
    move = Move(
        items=set(),
        from_bank=state.boat_position,
        to_bank=target_bank,
        move_number=state.move_number + 1
    )
    if is_move_safe(state, move):
        moves.append(move)
    
    # Farmer can move with one item
    for item in current_bank:
        if item != 'farmer':
            move = Move(
                items={item},
                from_bank=state.boat_position,
                to_bank=target_bank,
                move_number=state.move_number + 1
            )
            if is_move_safe(state, move):
                moves.append(move)
    
    return moves


def apply_move(state: PuzzleState, move: Move) -> PuzzleState:
    """Apply a move to the state and return the new state."""
    new_state = state.copy()
    
    if move.from_bank == 'left':
        new_state.left_bank.remove('farmer')
        for item in move.items:
            new_state.left_bank.remove(item)
        new_state.right_bank.add('farmer')
        for item in move.items:
            new_state.right_bank.add(item)
    else:
        new_state.right_bank.remove('farmer')
        for item in move.items:
            new_state.right_bank.remove(item)
        new_state.left_bank.add('farmer')
        for item in move.items:
            new_state.left_bank.add(item)
    
    new_state.boat_position = move.to_bank
    new_state.move_number = move.move_number
    
    return new_state


def is_move_safe(state: PuzzleState, move: Move) -> bool:
    """Check if a move results in a safe state."""
    new_state = apply_move(state, move)
    return validate_state_safety(new_state)


def validate_state_safety(state: PuzzleState) -> bool:
    """Validate that the state is safe (no forbidden combinations)."""
    # Check left bank
    if 'farmer' not in state.left_bank:
        if 'wolf' in state.left_bank and 'goat' in state.left_bank:
            return False
        if 'goat' in state.left_bank and 'cabbage' in state.left_bank:
            return False
    
    # Check right bank
    if 'farmer' not in state.right_bank:
        if 'wolf' in state.right_bank and 'goat' in state.right_bank:
            return False
        if 'goat' in state.right_bank and 'cabbage' in state.right_bank:
            return False
    
    return True


def is_goal_state(state: PuzzleState) -> bool:
    """Check if the state is the goal state (all items on right bank)."""
    return len(state.left_bank) == 0 and len(state.right_bank) == 4
