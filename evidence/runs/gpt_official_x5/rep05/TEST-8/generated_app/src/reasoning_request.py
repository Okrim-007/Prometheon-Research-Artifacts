from __future__ import annotations
from typing import Any
from puzzle_state import PuzzleState

class ReasoningRequest:
    def __init__(self, current_state: PuzzleState, goal_state: PuzzleState):
        self.current_state = current_state
        self.goal_state = goal_state

    def to_dict(self) -> dict[str, Any]:
        return {
            'current_state': {
                'left_bank': sorted(self.current_state.left_bank),
                'right_bank': sorted(self.current_state.right_bank),
                'boat_on_left': self.current_state.boat_on_left
            },
            'goal_state': {
                'left_bank': sorted(self.goal_state.left_bank),
                'right_bank': sorted(self.goal_state.right_bank),
                'boat_on_left': self.goal_state.boat_on_left
            }
        }
