from typing import Optional, List
from src.models import PuzzleState, Move

class PuzzleStateManager:
    def __init__(self, initial_state: PuzzleState):
        self._state = initial_state

    def get_state(self) -> PuzzleState:
        return self._state

    def apply_move(self, move: Move) -> None:
        board = [row[:] for row in self._state.board]
        fr, fc = move.from_pos
        tr, tc = move.to_pos
        # Move the tile
        board[tr][tc] = board[fr][fc]
        board[fr][fc] = 0
        self._state = PuzzleState(board=board)

class MoveHistoryLogger:
    def __init__(self, filepath: Optional[str] = None):
        self.filepath = filepath
        if self.filepath:
            with open(self.filepath, 'w', encoding='utf-8') as f:
                f.write('Move History Log\n')

    def log_move(self, move: Move) -> None:
        if not self.filepath:
            return
        with open(self.filepath, 'a', encoding='utf-8') as f:
            f.write(f'Move from {move.from_pos} to {move.to_pos}\n')
