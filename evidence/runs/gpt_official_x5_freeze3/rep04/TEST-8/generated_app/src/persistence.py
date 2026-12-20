from typing import List, Optional
from puzzle_state import PuzzleState
from move import Move
import datetime

class StateManager:
    def __init__(self):
        self.history: List[tuple[PuzzleState, Move]] = []
        self.current_state: Optional[PuzzleState] = None

    def set_initial_state(self, state: PuzzleState) -> None:
        self.current_state = state

    def apply_move(self, move: Move, new_state: PuzzleState) -> None:
        self.history.append((self.current_state, move))
        self.current_state = new_state

    def get_history(self) -> List[tuple[PuzzleState, Move]]:
        return self.history

class Logger:
    def __init__(self, filename: str):
        self.filename = filename
        with open(self.filename, "w", encoding="utf-8") as f:
            f.write(f"Log started at {datetime.datetime.now()}\n")

    def log_state(self, state: PuzzleState) -> None:
        with open(self.filename, "a", encoding="utf-8") as f:
            f.write(f"State:\n{state}\n")

    def log_move(self, move: Move) -> None:
        with open(self.filename, "a", encoding="utf-8") as f:
            f.write(f"Move: {move}\n")
