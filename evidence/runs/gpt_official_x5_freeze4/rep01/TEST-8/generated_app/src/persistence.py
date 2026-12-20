from src.entities import PuzzleState, Move
from typing import List, Optional
import json
import os

class PuzzleSessionManager:
    def __init__(self, initial_state: PuzzleState, log_file: Optional[str] = None):
        self.current_state = initial_state
        self.history: List[Move] = []
        self.log_file = log_file
        if self.log_file:
            # Create or clear the log file
            with open(self.log_file, 'w', encoding='utf-8') as f:
                f.write('')

    def apply_move(self, move: Move, new_state: PuzzleState) -> None:
        self.history.append(move)
        self.current_state = new_state
        if self.log_file:
            self._log_move(move, new_state)

    def _log_move(self, move: Move, state: PuzzleState) -> None:
        entry = {
            'move': {
                'from_pos': move.from_pos,
                'to_pos': move.to_pos,
                'description': move.description
            },
            'state': state.board
        }
        with open(self.log_file, 'a', encoding='utf-8') as f:
            f.write(json.dumps(entry) + '\n')
