from dataclasses import dataclass
from typing import List, Optional

@dataclass(frozen=True)
class PuzzleState:
    # Example: a simple 3x3 sliding puzzle represented as a list of lists
    board: List[List[int]]  # 0 represents the empty space

    def __str__(self) -> str:
        return '\n'.join(' '.join(str(cell) for cell in row) for row in self.board)

@dataclass(frozen=True)
class Move:
    # Example move: slide tile number in a direction
    tile: int
    direction: str  # 'up', 'down', 'left', 'right'

@dataclass(frozen=True)
class Solution:
    moves: List[Move]
    final_state: PuzzleState
