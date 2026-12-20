from dataclasses import dataclass
from typing import List, Tuple

@dataclass(frozen=True)
class Move:
    from_pos: Tuple[int, int]
    to_pos: Tuple[int, int]

@dataclass
class PuzzleState:
    board: List[List[int]]  # 0 represents empty, other ints represent tiles

    def find_empty(self) -> Tuple[int, int]:
        for r, row in enumerate(self.board):
            for c, val in enumerate(row):
                if val == 0:
                    return (r, c)
        raise ValueError("No empty space found in the puzzle")

    def apply_move(self, move: Move) -> None:
        r1, c1 = move.from_pos
        r2, c2 = move.to_pos
        self.board[r2][c2], self.board[r1][c1] = self.board[r1][c1], self.board[r2][c2]

    def copy(self) -> 'PuzzleState':
        return PuzzleState([row[:] for row in self.board])
