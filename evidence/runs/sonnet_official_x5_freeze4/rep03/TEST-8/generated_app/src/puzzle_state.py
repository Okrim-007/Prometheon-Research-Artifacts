from dataclasses import dataclass
from typing import Set, List, Optional
from datetime import datetime

@dataclass
class PuzzleState:
    left_bank: Set[str]
    right_bank: Set[str]
    boat_position: str
    
    def copy(self):
        return PuzzleState(
            left_bank=self.left_bank.copy(),
            right_bank=self.right_bank.copy(),
            boat_position=self.boat_position
        )
    
    def to_dict(self):
        return {
            'left_bank': list(self.left_bank),
            'right_bank': list(self.right_bank),
            'boat_position': self.boat_position
        }

@dataclass
class Move:
    passenger: Optional[str]
    from_bank: str
    to_bank: str
    timestamp: str
    
    def to_dict(self):
        return {
            'passenger': self.passenger,
            'from_bank': self.from_bank,
            'to_bank': self.to_bank,
            'timestamp': self.timestamp
        }

def is_safe(bank: Set[str]) -> bool:
    if 'wolf' in bank and 'goat' in bank and 'farmer' not in bank:
        return False
    if 'goat' in bank and 'cabbage' in bank and 'farmer' not in bank:
        return False
    return True

def validate_move(state: PuzzleState, move: Move) -> bool:
    if move.from_bank != state.boat_position:
        return False
    
    current_bank = state.left_bank if move.from_bank == 'left' else state.right_bank
    
    if move.passenger is not None and move.passenger not in current_bank:
        return False
    
    if 'farmer' not in current_bank:
        return False
    
    new_state = state.copy()
    from_bank_set = new_state.left_bank if move.from_bank == 'left' else new_state.right_bank
    to_bank_set = new_state.left_bank if move.to_bank == 'left' else new_state.right_bank
    
    from_bank_set.remove('farmer')
    to_bank_set.add('farmer')
    
    if move.passenger is not None:
        from_bank_set.remove(move.passenger)
        to_bank_set.add(move.passenger)
    
    if not is_safe(from_bank_set) or not is_safe(to_bank_set):
        return False
    
    return True

def is_goal_state(state: PuzzleState) -> bool:
    return len(state.left_bank) == 0 and state.boat_position == 'right'

def generate_valid_moves(state: PuzzleState) -> List[Move]:
    valid_moves = []
    current_bank = state.left_bank if state.boat_position == 'left' else state.right_bank
    target_bank = 'right' if state.boat_position == 'left' else 'left'
    
    move_alone = Move(
        passenger=None,
        from_bank=state.boat_position,
        to_bank=target_bank,
        timestamp=datetime.now().isoformat()
    )
    if validate_move(state, move_alone):
        valid_moves.append(move_alone)
    
    for entity in current_bank:
        if entity != 'farmer':
            move = Move(
                passenger=entity,
                from_bank=state.boat_position,
                to_bank=target_bank,
                timestamp=datetime.now().isoformat()
            )
            if validate_move(state, move):
                valid_moves.append(move)
    
    return valid_moves
