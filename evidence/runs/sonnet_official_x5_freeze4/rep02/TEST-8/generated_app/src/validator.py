from src.models import PuzzleState


def check_constraints(state: PuzzleState) -> bool:
    """Check if state violates wolf-goat or goat-cabbage constraints."""
    # Check left bank
    if 'goat' in state.left_bank:
        if state.boat_position != 'left':
            if 'wolf' in state.left_bank or 'cabbage' in state.left_bank:
                return False
    
    # Check right bank
    if 'goat' in state.right_bank:
        if state.boat_position != 'right':
            if 'wolf' in state.right_bank or 'cabbage' in state.right_bank:
                return False
    
    return True


def validate_state(state: PuzzleState) -> bool:
    """Validate that a puzzle state is legal."""
    # Check all items are accounted for
    all_items = state.left_bank | state.right_bank
    expected_items = {'wolf', 'goat', 'cabbage'}
    
    if all_items != expected_items:
        return False
    
    # Check no item is on both banks
    if state.left_bank & state.right_bank:
        return False
    
    # Check boat position is valid
    if state.boat_position not in ('left', 'right'):
        return False
    
    # Check constraints
    return check_constraints(state)


def is_win_state(state: PuzzleState) -> bool:
    """Check if state represents a winning condition."""
    return (
        len(state.right_bank) == 3 and
        state.right_bank == {'wolf', 'goat', 'cabbage'} and
        validate_state(state)
    )
