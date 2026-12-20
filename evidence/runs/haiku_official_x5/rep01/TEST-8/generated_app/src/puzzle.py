from dataclasses import dataclass, field
from typing import List, Set, Tuple
from enum import Enum

class Side(Enum):
    LEFT = 'left'
    RIGHT = 'right'

@dataclass
class Entity:
    name: str
    entity_type: str
    can_row: bool = False

@dataclass
class PuzzleState:
    state_id: int = 0
    left_side: Set[str] = field(default_factory=set)
    right_side: Set[str] = field(default_factory=set)
    boat_location: Side = Side.LEFT
    parent_state_id: int = -1
    move_description: str = ''

    def __hash__(self):
        return hash((frozenset(self.left_side), frozenset(self.right_side), self.boat_location))

    def __eq__(self, other):
        if not isinstance(other, PuzzleState):
            return False
        return (self.left_side == other.left_side and 
                self.right_side == other.right_side and 
                self.boat_location == other.boat_location)

@dataclass
class Move:
    from_state_id: int
    to_state_id: int
    entities_moved: List[str]
    description: str

@dataclass
class Solution:
    initial_state_id: int
    goal_state_id: int
    moves: List[Move] = field(default_factory=list)
    states: List[PuzzleState] = field(default_factory=list)

def validate_state(state: PuzzleState, entities: dict) -> Tuple[bool, str]:
    farmer_left = 'farmer' in state.left_side
    farmer_right = 'farmer' in state.right_side
    
    if not farmer_left and not farmer_right:
        return False, 'Farmer must be on one side'
    
    if farmer_left:
        fox_left = 'fox' in state.left_side
        goose_left = 'goose' in state.left_side
        grain_left = 'grain' in state.left_side
        
        if fox_left and goose_left:
            return False, 'Fox and goose cannot be alone on left'
        if goose_left and grain_left:
            return False, 'Goose and grain cannot be alone on left'
    
    if farmer_right:
        fox_right = 'fox' in state.right_side
        goose_right = 'goose' in state.right_side
        grain_right = 'grain' in state.right_side
        
        if fox_right and goose_right:
            return False, 'Fox and goose cannot be alone on right'
        if goose_right and grain_right:
            return False, 'Goose and grain cannot be alone on right'
    
    return True, 'Valid'

def apply_constraints(state: PuzzleState) -> bool:
    valid, _ = validate_state(state, {})
    return valid
