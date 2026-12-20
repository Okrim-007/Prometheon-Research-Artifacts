from typing import List, Set
from src.models import PuzzleState, Move
from src.validator import validate_state


def generate_valid_moves(state: PuzzleState) -> List[Move]:
    """Generate all valid moves from current state."""
    valid_moves = []
    
    if state.boat_position == 'left':
        source_bank = state.left_bank
        dest_bank = state.right_bank
        new_boat_pos = 'right'
    else:
        source_bank = state.right_bank
        dest_bank = state.left_bank
        new_boat_pos = 'left'
    
    # Generate moves: boat alone, boat with 1 item, boat with 2 items
    items_list = list(source_bank)
    
    # Move boat alone
    new_state = PuzzleState(
        left_bank=frozenset(state.left_bank if new_boat_pos == 'right' else state.right_bank),
        right_bank=frozenset(state.right_bank if new_boat_pos == 'right' else state.left_bank),
        boat_position=new_boat_pos
    )
    if validate_state(new_state):
        valid_moves.append(Move(
            from_state=state,
            to_state=new_state,
            items_moved=frozenset()
        ))
    
    # Move boat with 1 item
    for item in items_list:
        new_source = source_bank - {item}
        new_dest = dest_bank | {item}
        
        if new_boat_pos == 'right':
            new_state = PuzzleState(
                left_bank=frozenset(new_source),
                right_bank=frozenset(new_dest),
                boat_position=new_boat_pos
            )
        else:
            new_state = PuzzleState(
                left_bank=frozenset(new_dest),
                right_bank=frozenset(new_source),
                boat_position=new_boat_pos
            )
        
        if validate_state(new_state):
            valid_moves.append(Move(
                from_state=state,
                to_state=new_state,
                items_moved=frozenset([item])
            ))
    
    # Move boat with 2 items
    for i, item1 in enumerate(items_list):
        for item2 in items_list[i+1:]:
            new_source = source_bank - {item1, item2}
            new_dest = dest_bank | {item1, item2}
            
            if new_boat_pos == 'right':
                new_state = PuzzleState(
                    left_bank=frozenset(new_source),
                    right_bank=frozenset(new_dest),
                    boat_position=new_boat_pos
                )
            else:
                new_state = PuzzleState(
                    left_bank=frozenset(new_dest),
                    right_bank=frozenset(new_source),
                    boat_position=new_boat_pos
                )
            
            if validate_state(new_state):
                valid_moves.append(Move(
                    from_state=state,
                    to_state=new_state,
                    items_moved=frozenset([item1, item2])
                ))
    
    return valid_moves


def apply_move(state: PuzzleState, move: Move) -> PuzzleState:
    """Apply a move to a state and return new state."""
    return move.to_state
