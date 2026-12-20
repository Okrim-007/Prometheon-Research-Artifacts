from typing import Set

class PuzzleState:
    def __init__(self, left_bank: Set[str], right_bank: Set[str], boat_position: str):
        self.left_bank = set(left_bank)
        self.right_bank = set(right_bank)
        self.boat_position = boat_position  # 'left' or 'right'

    def is_goal(self) -> bool:
        # Goal: all items on right bank
        return len(self.left_bank) == 0

    def __eq__(self, other) -> bool:
        if not isinstance(other, PuzzleState):
            return False
        return (self.left_bank == other.left_bank and
                self.right_bank == other.right_bank and
                self.boat_position == other.boat_position)

    def __hash__(self) -> int:
        return hash((frozenset(self.left_bank), frozenset(self.right_bank), self.boat_position))

    def __repr__(self) -> str:
        return (f"PuzzleState(left_bank={sorted(self.left_bank)}, "
                f"right_bank={sorted(self.right_bank)}, boat_position='{self.boat_position}')")
