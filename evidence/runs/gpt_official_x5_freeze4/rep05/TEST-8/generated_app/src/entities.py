from dataclasses import dataclass
from typing import List, Optional

@dataclass(frozen=True)
class PuzzleState:
    # Example: represent puzzle state as a tuple of integers
    # Adjust fields as needed for the actual puzzle
    tiles: tuple[int, ...]

@dataclass(frozen=True)
class Move:
    # Example: represent a move by the tile to move or direction
    description: str

@dataclass(frozen=True)
class ReasoningRequest:
    state: PuzzleState

@dataclass(frozen=True)
class ReasoningResponse:
    valid_moves: List[Move]
    solution_steps: Optional[List[Move]] = None
