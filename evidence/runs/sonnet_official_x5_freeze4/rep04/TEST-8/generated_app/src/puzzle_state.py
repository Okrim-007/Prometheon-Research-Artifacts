"""Core puzzle state representation and validation logic."""
from dataclasses import dataclass
from typing import List, Tuple


@dataclass(frozen=True)
class Move:
    """Represents a single move in the puzzle."""
    from_pos: Tuple[int, int]
    to_pos: Tuple[int, int]
    piece: str
    
    def __str__(self):
        return f"{self.piece} from {self.from_pos} to {self.to_pos}"


@dataclass(frozen=True)
class PuzzleState:
    """Immutable representation of puzzle state."""
    board: Tuple[Tuple[str, ...], ...]
    move_count: int = 0
    
    def __str__(self):
        lines = []
        for row in self.board:
            lines.append(" ".join(cell if cell else "." for cell in row))
        return "\n".join(lines)
    
    def get_piece(self, pos: Tuple[int, int]) -> str:
        """Get piece at position."""
        row, col = pos
        if 0 <= row < len(self.board) and 0 <= col < len(self.board[0]):
            return self.board[row][col]
        return ""
    
    def apply_move(self, move: Move) -> "PuzzleState":
        """Apply a move and return new state."""
        new_board = [list(row) for row in self.board]
        from_row, from_col = move.from_pos
        to_row, to_col = move.to_pos
        new_board[to_row][to_col] = new_board[from_row][from_col]
        new_board[from_row][from_col] = ""
        return PuzzleState(
            board=tuple(tuple(row) for row in new_board),
            move_count=self.move_count + 1
        )


def validate_state(state: PuzzleState) -> bool:
    """Validate that puzzle state is well-formed."""
    if not state.board:
        return False
    row_len = len(state.board[0])
    for row in state.board:
        if len(row) != row_len:
            return False
    return True
