from typing import List
from move import Move

class MovesHistory:
    def __init__(self):
        self.moves: List[Move] = []

    def log_move(self, move: Move) -> None:
        self.moves.append(move)

    def load_history(self) -> List[Move]:
        return self.moves.copy()
