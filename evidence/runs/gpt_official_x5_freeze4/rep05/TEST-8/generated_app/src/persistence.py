from typing import List, Optional
from src.entities import PuzzleState, Move

class PuzzleStateManager:
    def __init__(self, initial_state: PuzzleState):
        self._state = initial_state

    def get_state(self) -> PuzzleState:
        return self._state

    def update_state(self, new_state: PuzzleState) -> None:
        self._state = new_state

class MoveLogger:
    def __init__(self, filepath: Optional[str] = None):
        self.filepath = filepath
        if self.filepath:
            with open(self.filepath, 'w', encoding='utf-8') as f:
                f.write('')  # clear file

    def log_move(self, move: Move) -> None:
        if self.filepath:
            with open(self.filepath, 'a', encoding='utf-8') as f:
                f.write(move.description + '\n')
