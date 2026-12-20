from __future__ import annotations
from typing import Set, FrozenSet

class PuzzleState:
    def __init__(self, left_bank: Set[str], right_bank: Set[str], boat_on_left: bool):
        self.left_bank: FrozenSet[str] = frozenset(left_bank)
        self.right_bank: FrozenSet[str] = frozenset(right_bank)
        self.boat_on_left: bool = boat_on_left

    def is_valid(self) -> bool:
        # Example validation: no forbidden combinations on either bank
        # For demonstration, assume no item can be left alone with 'wolf' without 'shepherd'
        # This is a placeholder for actual puzzle rules
        def forbidden(bank: FrozenSet[str]) -> bool:
            if 'wolf' in bank and 'sheep' in bank and 'shepherd' not in bank:
                return True
            if 'sheep' in bank and 'cabbage' in bank and 'shepherd' not in bank:
                return True
            return False

        return not (forbidden(self.left_bank) or forbidden(self.right_bank))

    def move_item(self, item: str) -> PuzzleState:
        if self.boat_on_left:
            if item not in self.left_bank:
                raise ValueError(f"Item {item} not on left bank to move")
            new_left = set(self.left_bank)
            new_right = set(self.right_bank)
            new_left.remove(item)
            new_right.add(item)
            new_boat_on_left = False
        else:
            if item not in self.right_bank:
                raise ValueError(f"Item {item} not on right bank to move")
            new_left = set(self.left_bank)
            new_right = set(self.right_bank)
            new_right.remove(item)
            new_left.add(item)
            new_boat_on_left = True
        return PuzzleState(new_left, new_right, new_boat_on_left)

    def move_nothing(self) -> PuzzleState:
        # Move boat alone
        return PuzzleState(set(self.left_bank), set(self.right_bank), not self.boat_on_left)

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, PuzzleState):
            return False
        return (self.left_bank == other.left_bank and
                self.right_bank == other.right_bank and
                self.boat_on_left == other.boat_on_left)

    def __hash__(self) -> int:
        return hash((self.left_bank, self.right_bank, self.boat_on_left))

    def __repr__(self) -> str:
        return (f"PuzzleState(left_bank={sorted(self.left_bank)}, "
                f"right_bank={sorted(self.right_bank)}, boat_on_left={self.boat_on_left})")
