from dataclasses import dataclass
from typing import List
from puzzle_state import PuzzleState
from move import Move

@dataclass
class ReasoningRequest:
    current_state: PuzzleState

@dataclass
class ReasoningResponse:
    valid_moves: List[Move]
