import hashlib
from typing import FrozenSet, Tuple

class PuzzleState:
    def __init__(self, left_bank: FrozenSet[str], right_bank: FrozenSet[str], boat_location: str, moves: Tuple[str, ...] = ()):
        self.left_bank = left_bank
        self.right_bank = right_bank
        self.boat_location = boat_location
        self.moves = moves
    
    def state_hash(self) -> str:
        state_str = f"{sorted(self.left_bank)}|{sorted(self.right_bank)}|{self.boat_location}"
        return hashlib.md5(state_str.encode()).hexdigest()
    
    def __eq__(self, other):
        if not isinstance(other, PuzzleState):
            return False
        return (self.left_bank == other.left_bank and 
                self.right_bank == other.right_bank and 
                self.boat_location == other.boat_location)
    
    def __hash__(self):
        return hash((frozenset(self.left_bank), frozenset(self.right_bank), self.boat_location))
    
    def __repr__(self):
        return f"PuzzleState(left={self.left_bank}, right={self.right_bank}, boat={self.boat_location})"

INITIAL_STATE = PuzzleState(
    left_bank=frozenset(['wolf', 'goat', 'cabbage']),
    right_bank=frozenset(),
    boat_location='left'
)

GOAL_STATE = PuzzleState(
    left_bank=frozenset(),
    right_bank=frozenset(['wolf', 'goat', 'cabbage']),
    boat_location='right'
)
