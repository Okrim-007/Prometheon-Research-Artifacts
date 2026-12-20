from typing import Set

class PuzzleState:
    def __init__(self, left_bank: Set[str], right_bank: Set[str], boat_position: str):
        self.left_bank = set(left_bank)
        self.right_bank = set(right_bank)
        self.boat_position = boat_position  # 'left' or 'right'

    def is_goal_state(self) -> bool:
        # Goal: all items on right bank
        return len(self.left_bank) == 0

    def move_item(self, item: str) -> None:
        if self.boat_position == 'left':
            if item not in self.left_bank:
                raise ValueError(f"Item {item} not on left bank")
            self.left_bank.remove(item)
            self.right_bank.add(item)
            self.boat_position = 'right'
        else:
            if item not in self.right_bank:
                raise ValueError(f"Item {item} not on right bank")
            self.right_bank.remove(item)
            self.left_bank.add(item)
            self.boat_position = 'left'

    def get_items_on_bank(self, bank: str) -> Set[str]:
        if bank == 'left':
            return set(self.left_bank)
        elif bank == 'right':
            return set(self.right_bank)
        else:
            raise ValueError(f"Unknown bank: {bank}")

    def copy(self) -> 'PuzzleState':
        return PuzzleState(self.left_bank, self.right_bank, self.boat_position)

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
