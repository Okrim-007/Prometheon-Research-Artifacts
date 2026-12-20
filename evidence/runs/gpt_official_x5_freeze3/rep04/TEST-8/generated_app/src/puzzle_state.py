from dataclasses import dataclass, field
from typing import Set

@dataclass(frozen=True)
class PuzzleState:
    left_bank: Set[str] = field(default_factory=set)
    right_bank: Set[str] = field(default_factory=set)
    boat_position: str = "left"  # either 'left' or 'right'

    def is_goal(self) -> bool:
        # Goal: all items on right bank
        return len(self.left_bank) == 0 and len(self.right_bank) > 0 and self.boat_position == "right"

    def __str__(self) -> str:
        return (f"Left bank: {sorted(self.left_bank)}\n"
                f"Right bank: {sorted(self.right_bank)}\n"
                f"Boat position: {self.boat_position}")
