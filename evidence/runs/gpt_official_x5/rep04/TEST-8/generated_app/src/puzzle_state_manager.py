from src.entities import PuzzleState, Move
from typing import Optional
import os

class PuzzleStateManager:
    def __init__(self, log_file: Optional[str] = None):
        self.current_state: Optional[PuzzleState] = None
        self.log_file = log_file
        if self.log_file:
            # Ensure log file directory exists
            os.makedirs(os.path.dirname(self.log_file), exist_ok=True)

    def set_initial_state(self, state: PuzzleState) -> None:
        self.current_state = state
        self._log_state(f"Initial state set: {state.state_str}")

    def apply_move(self, move: Move) -> None:
        if self.current_state is None:
            raise ValueError("No current state set.")
        # For demonstration, update state string by appending move description
        new_state_str = f"{self.current_state.state_str} -> {move.description}"
        self.current_state = PuzzleState(state_str=new_state_str)
        self._log_state(f"Applied move: {move.description}")

    def get_current_state(self) -> Optional[PuzzleState]:
        return self.current_state

    def _log_state(self, message: str) -> None:
        if self.log_file:
            with open(self.log_file, "a", encoding="utf-8") as f:
                f.write(message + "\n")
