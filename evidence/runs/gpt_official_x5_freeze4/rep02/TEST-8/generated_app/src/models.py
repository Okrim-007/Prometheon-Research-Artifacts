from dataclasses import dataclass
from typing import List, Optional

@dataclass(frozen=True)
class PuzzleState:
    board: List[List[int]]  # 2D list representing the puzzle board

@dataclass(frozen=True)
class Move:
    from_pos: tuple[int, int]
    to_pos: tuple[int, int]

@dataclass(frozen=True)
class ReasoningRequest:
    state: PuzzleState

@dataclass(frozen=True)
class ReasoningResponse:
    valid_moves: List[Move]
    is_solved: bool
