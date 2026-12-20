"""Models puzzle state, entities, and state validation logic."""

from dataclasses import dataclass
from typing import List, Set, Tuple
from enum import Enum


class Entity(Enum):
    """Entities in the wolf-goat-cabbage puzzle."""
    FARMER = "farmer"
    WOLF = "wolf"
    GOAT = "goat"
    CABBAGE = "cabbage"


class Bank(Enum):
    """River banks."""
    LEFT = "left"
    RIGHT = "right"


@dataclass(frozen=True)
class PuzzleState:
    """Immutable puzzle state representation."""
    left_bank: frozenset[Entity]
    right_bank: frozenset[Entity]
    farmer_position: Bank
    
    def __hash__(self):
        return hash((self.left_bank, self.right_bank, self.farmer_position))
    
    def __eq__(self, other):
        if not isinstance(other, PuzzleState):
            return False
        return (self.left_bank == other.left_bank and 
                self.right_bank == other.right_bank and 
                self.farmer_position == other.farmer_position)


@dataclass(frozen=True)
class Move:
    """Represents a move in the puzzle."""
    entity: Entity | None  # None means farmer crosses alone
    
    def __str__(self):
        if self.entity is None:
            return "Farmer crosses alone"
        return f"Farmer crosses with {self.entity.value}"


def validate_state(state: PuzzleState) -> bool:
    """Validates that a state is safe (no unsafe combinations left alone)."""
    # Farmer must be on one bank
    if state.farmer_position == Bank.LEFT:
        if Entity.FARMER not in state.left_bank:
            return False
        unattended_bank = state.right_bank
    else:
        if Entity.FARMER not in state.right_bank:
            return False
        unattended_bank = state.left_bank
    
    # Check unsafe combinations on unattended bank
    if Entity.WOLF in unattended_bank and Entity.GOAT in unattended_bank:
        return False
    if Entity.GOAT in unattended_bank and Entity.CABBAGE in unattended_bank:
        return False
    
    return True


def generate_valid_moves(state: PuzzleState) -> List[Tuple[Move, PuzzleState]]:
    """Generates all valid moves from the current state."""
    valid_moves = []
    
    if state.farmer_position == Bank.LEFT:
        current_bank = state.left_bank
        other_bank = state.right_bank
        new_farmer_pos = Bank.RIGHT
    else:
        current_bank = state.right_bank
        other_bank = state.left_bank
        new_farmer_pos = Bank.LEFT
    
    # Try moving farmer alone
    new_current = current_bank - {Entity.FARMER}
    new_other = other_bank | {Entity.FARMER}
    new_state = PuzzleState(
        left_bank=new_current if state.farmer_position == Bank.LEFT else new_other,
        right_bank=new_other if state.farmer_position == Bank.LEFT else new_current,
        farmer_position=new_farmer_pos
    )
    if validate_state(new_state):
        valid_moves.append((Move(None), new_state))
    
    # Try moving farmer with each entity on current bank
    for entity in current_bank:
        if entity == Entity.FARMER:
            continue
        
        new_current = current_bank - {Entity.FARMER, entity}
        new_other = other_bank | {Entity.FARMER, entity}
        new_state = PuzzleState(
            left_bank=new_current if state.farmer_position == Bank.LEFT else new_other,
            right_bank=new_other if state.farmer_position == Bank.LEFT else new_current,
            farmer_position=new_farmer_pos
        )
        if validate_state(new_state):
            valid_moves.append((Move(entity), new_state))
    
    return valid_moves


def is_goal_state(state: PuzzleState) -> bool:
    """Checks if the state is the goal state (all entities on right bank)."""
    return (len(state.right_bank) == 4 and 
            Entity.FARMER in state.right_bank and
            Entity.WOLF in state.right_bank and
            Entity.GOAT in state.right_bank and
            Entity.CABBAGE in state.right_bank)
