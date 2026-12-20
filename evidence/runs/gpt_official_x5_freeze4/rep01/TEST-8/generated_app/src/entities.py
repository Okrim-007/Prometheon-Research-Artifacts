from dataclasses import dataclass
from typing import List, Optional

@dataclass(frozen=True)
class PuzzleState:
    board: List[List[Optional[str]]]  # 2D board with optional string pieces or empty

@dataclass(frozen=True)
class Move:
    from_pos: tuple[int, int]
    to_pos: tuple[int, int]
    description: Optional[str] = None

@dataclass(frozen=True)
class ReasoningRequest:
    current_state: PuzzleState
    valid_moves: List[Move]

@dataclass(frozen=True)
class ReasoningResponse:
    chosen_move: Optional[Move]
    message: Optional[str] = None
