from typing import List
from puzzle_state import PuzzleState
from move import Move

class ReasoningRequest:
    def __init__(self, current_state: PuzzleState):
        self.current_state = current_state

class ReasoningResponse:
    def __init__(self, moves: List[Move]):
        self.moves = moves
