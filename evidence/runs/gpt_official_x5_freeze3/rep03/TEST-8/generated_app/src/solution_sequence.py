from typing import List
from src.move import Move

class SolutionSequence:
    def __init__(self):
        self.moves: List[Move] = []

    def add_move(self, move: Move) -> None:
        self.moves.append(move)

    def __iter__(self):
        return iter(self.moves)

    def __len__(self) -> int:
        return len(self.moves)

    def __repr__(self) -> str:
        return f"SolutionSequence(moves={self.moves})"
