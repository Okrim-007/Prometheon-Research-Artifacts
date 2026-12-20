from __future__ import annotations
from typing import List
from move import Move

class ReasoningResponse:
    def __init__(self, valid_moves: List[Move], solution_sequence: List[Move]):
        self.valid_moves = valid_moves
        self.solution_sequence = solution_sequence

    def __repr__(self) -> str:
        return f"ReasoningResponse(valid_moves={self.valid_moves}, solution_sequence={self.solution_sequence})"
