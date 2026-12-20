from dataclasses import dataclass, field
from typing import Set, Tuple, List
from enum import Enum

class Side(Enum):
    LEFT = 'left'
    RIGHT = 'right'

@dataclass(frozen=True)
class Entity:
    name: str
    entity_type: str

@dataclass(frozen=True)
class PuzzleState:
    left_side: frozenset
    right_side: frozenset
    boat_side: Side
    state_id: int = field(default=0)
    parent_state_id: int = field(default=-1)

@dataclass(frozen=True)
class Move:
    entities_moved: frozenset
    from_side: Side
    to_side: Side

@dataclass
class Solution:
    moves: List[Move]
    states: List[PuzzleState]
    step_count: int

def validate_state(state: PuzzleState) -> bool:
    """Validate that a state satisfies all constraints."""
    for side in [state.left_side, state.right_side]:
        if not side:
            continue
        
        has_farmer = any(e.entity_type == 'farmer' for e in side)
        has_fox = any(e.entity_type == 'fox' for e in side)
        has_goose = any(e.entity_type == 'goose' for e in side)
        has_grain = any(e.entity_type == 'grain' for e in side)
        
        if not has_farmer:
            if has_fox and has_goose:
                return False
            if has_goose and has_grain:
                return False
    
    return True

def apply_constraints(state: PuzzleState) -> bool:
    """Apply constraints to determine if state is valid."""
    return validate_state(state)

def state_to_tuple(state: PuzzleState) -> Tuple:
    """Convert state to hashable tuple for deduplication."""
    return (frozenset(state.left_side), frozenset(state.right_side), state.boat_side)
