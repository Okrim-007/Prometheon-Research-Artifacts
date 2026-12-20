from dataclasses import dataclass
from typing import List, Optional

@dataclass(frozen=True)
class PuzzleState:
    # Represent the puzzle state as a string for simplicity
    state_str: str

@dataclass(frozen=True)
class Move:
    # Represent a move as a string description
    description: str

@dataclass(frozen=True)
class ReasoningRequest:
    current_state: PuzzleState

@dataclass(frozen=True)
class ReasoningResponse:
    valid_moves: List[Move]
