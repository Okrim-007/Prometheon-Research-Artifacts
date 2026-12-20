from __future__ import annotations

class Move:
    def __init__(self, item: str, from_left: bool):
        self.item = item
        self.from_left = from_left

    def __repr__(self) -> str:
        side = 'left' if self.from_left else 'right'
        return f"Move(item={self.item!r}, from_{side})"

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Move):
            return False
        return self.item == other.item and self.from_left == other.from_left

    def __hash__(self) -> int:
        return hash((self.item, self.from_left))
