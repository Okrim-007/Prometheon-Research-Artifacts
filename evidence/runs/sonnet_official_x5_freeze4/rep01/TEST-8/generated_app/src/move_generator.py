"""Generate all valid moves from current puzzle state."""
from src.puzzle_state import PuzzleState, Move, validate_state, Location


def generate_valid_moves(state: PuzzleState) -> list[Move]:
    """Generate all valid moves from the current state."""
    valid_moves = []
    current_bank = state.farmer
    target_bank: Location = "right" if current_bank == "left" else "left"
    
    # Farmer can go alone
    new_state = PuzzleState(
        farmer=target_bank,
        wolf=state.wolf,
        goat=state.goat,
        cabbage=state.cabbage
    )
    if validate_state(new_state):
        valid_moves.append(Move(
            passenger=None,
            from_bank=current_bank,
            to_bank=target_bank
        ))
    
    # Farmer can take wolf if wolf is on same bank
    if state.wolf == current_bank:
        new_state = PuzzleState(
            farmer=target_bank,
            wolf=target_bank,
            goat=state.goat,
            cabbage=state.cabbage
        )
        if validate_state(new_state):
            valid_moves.append(Move(
                passenger="wolf",
                from_bank=current_bank,
                to_bank=target_bank
            ))
    
    # Farmer can take goat if goat is on same bank
    if state.goat == current_bank:
        new_state = PuzzleState(
            farmer=target_bank,
            wolf=state.wolf,
            goat=target_bank,
            cabbage=state.cabbage
        )
        if validate_state(new_state):
            valid_moves.append(Move(
                passenger="goat",
                from_bank=current_bank,
                to_bank=target_bank
            ))
    
    # Farmer can take cabbage if cabbage is on same bank
    if state.cabbage == current_bank:
        new_state = PuzzleState(
            farmer=target_bank,
            wolf=state.wolf,
            goat=state.goat,
            cabbage=target_bank
        )
        if validate_state(new_state):
            valid_moves.append(Move(
                passenger="cabbage",
                from_bank=current_bank,
                to_bank=target_bank
            ))
    
    return valid_moves
