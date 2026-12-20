from dataclasses import dataclass
from typing import List, Optional

@dataclass
class PuzzleState:
    board: List[List[Optional[int]]]  # 2D board with optional integers representing pieces or empty

@dataclass
class Move:
    from_row: int
    from_col: int
    to_row: int
    to_col: int

@dataclass
class ReasoningRequest:
    state: PuzzleState
    move: Move

@dataclass
class ReasoningResponse:
    success: bool
    message: str
    new_state: Optional[PuzzleState] = None
