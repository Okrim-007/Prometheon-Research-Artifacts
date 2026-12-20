from typing import List, Optional

class PuzzleState:
    def __init__(self, left_bank: List[str], right_bank: List[str], boat_on_left: bool, move_history: Optional[List['Move']] = None):
        self.left_bank = left_bank
        self.right_bank = right_bank
        self.boat_on_left = boat_on_left
        self.move_history = move_history if move_history is not None else []

    def is_finished(self) -> bool:
        # Puzzle is finished if all items are on the right bank
        return len(self.left_bank) == 0

    def move(self, move: 'Move') -> None:
        # Update the state by applying the move
        if self.boat_on_left:
            # Moving from left to right
            if move.item not in self.left_bank:
                raise ValueError(f"Item {move.item} not on left bank")
            self.left_bank.remove(move.item)
            self.right_bank.append(move.item)
            self.boat_on_left = False
        else:
            # Moving from right to left
            if move.item not in self.right_bank:
                raise ValueError(f"Item {move.item} not on right bank")
            self.right_bank.remove(move.item)
            self.left_bank.append(move.item)
            self.boat_on_left = True
        self.move_history.append(move)

    def current_bank(self) -> List[str]:
        return self.left_bank if self.boat_on_left else self.right_bank

    def __str__(self) -> str:
        left = ', '.join(sorted(self.left_bank))
        right = ', '.join(sorted(self.right_bank))
        boat_side = 'left' if self.boat_on_left else 'right'
        return f"Left bank: [{left}] | Right bank: [{right}] | Boat on: {boat_side}"