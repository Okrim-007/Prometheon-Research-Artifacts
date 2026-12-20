from dataclasses import dataclass, field
from datetime import datetime
from typing import List, Set, Optional


@dataclass(frozen=True)
class PuzzleState:
    """Immutable representation of puzzle state."""
    left_bank: frozenset[str]
    right_bank: frozenset[str]
    boat_position: str  # 'left' or 'right'
    
    def __hash__(self):
        return hash((self.left_bank, self.right_bank, self.boat_position))


@dataclass
class Move:
    """Represents a single move in the puzzle."""
    move_id: Optional[int] = None
    from_state: Optional[PuzzleState] = None
    to_state: Optional[PuzzleState] = None
    items_moved: frozenset[str] = field(default_factory=frozenset)
    timestamp: datetime = field(default_factory=lambda: datetime.utcnow())
    move_number: int = 0
    

@dataclass
class Solution:
    """Complete solution path for the puzzle."""
    solution_id: Optional[int] = None
    moves: List[Move] = field(default_factory=list)
    initial_state: Optional[PuzzleState] = None
    final_state: Optional[PuzzleState] = None
    timestamp: datetime = field(default_factory=lambda: datetime.utcnow())
    success: bool = False
    total_moves: int = 0
