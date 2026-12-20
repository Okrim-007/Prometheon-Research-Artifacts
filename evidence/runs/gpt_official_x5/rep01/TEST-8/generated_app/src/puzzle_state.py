from typing import Set, FrozenSet

class PuzzleState:
    def __init__(self, left_bank: Set[str], right_bank: Set[str], boat_on_left: bool):
        self.left_bank: FrozenSet[str] = frozenset(left_bank)
        self.right_bank: FrozenSet[str] = frozenset(right_bank)
        self.boat_on_left: bool = boat_on_left

    def is_valid(self) -> bool:
        # Example validation: no forbidden pairs alone on a bank
        # This is a placeholder for actual puzzle rules
        # For demonstration, assume no rules, always valid
        return True

    def move_item(self, item: str) -> 'PuzzleState':
        if self.boat_on_left:
            if item not in self.left_bank:
                raise ValueError(f"Item '{item}' not on left bank to move")
            new_left = set(self.left_bank)
            new_right = set(self.right_bank)
            new_left.remove(item)
            new_right.add(item)
            return PuzzleState(new_left, new_right, False)
        else:
            if item not in self.right_bank:
                raise ValueError(f"Item '{item}' not on right bank to move")
            new_left = set(self.left_bank)
            new_right = set(self.right_bank)
            new_right.remove(item)
            new_left.add(item)
            return PuzzleState(new_left, new_right, True)

    def items_on_current_bank(self) -> FrozenSet[str]:
        return self.left_bank if self.boat_on_left else self.right_bank

    def __eq__(self, other) -> bool:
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
