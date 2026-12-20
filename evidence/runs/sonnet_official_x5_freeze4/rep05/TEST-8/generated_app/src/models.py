"""Data models for puzzle state, moves, solutions, and reasoning system communication."""
from dataclasses import dataclass, field
from typing import Set, List, Optional


@dataclass
class PuzzleState:
    """Represents the current state of the puzzle."""
    left_bank: Set[str]
    right_bank: Set[str]
    boat_position: str  # 'left' or 'right'
    move_number: int

    def copy(self) -> 'PuzzleState':
        """Create a deep copy of the state."""
        return PuzzleState(
            left_bank=self.left_bank.copy(),
            right_bank=self.right_bank.copy(),
            boat_position=self.boat_position,
            move_number=self.move_number
        )


@dataclass
class Move:
    """Represents a move in the puzzle."""
    items: Set[str]  # Items being moved (can be empty for farmer alone)
    from_bank: str
    to_bank: str
    move_number: int


@dataclass
class Solution:
    """Represents a complete solution to the puzzle."""
    moves: List[Move]
    final_state: PuzzleState
    success: bool
    total_moves: int


@dataclass
class ReasoningRequest:
    """Request structure for reasoning system."""
    current_state: dict
    valid_moves: List[dict]
    move_history: List[dict]


@dataclass
class ReasoningResponse:
    """Response structure from reasoning system."""
    selected_move: Optional[dict]
    reasoning: str
