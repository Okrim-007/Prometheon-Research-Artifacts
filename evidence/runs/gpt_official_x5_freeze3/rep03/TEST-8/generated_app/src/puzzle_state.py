from typing import Set, Optional

class PuzzleState:
    def __init__(self, left_bank: Optional[Set[str]] = None, right_bank: Optional[Set[str]] = None, boat_on_left: bool = True):
        # Items on left bank
        self.left_bank: Set[str] = left_bank if left_bank is not None else set()
        # Items on right bank
        self.right_bank: Set[str] = right_bank if right_bank is not None else set()
        # Boat position: True if on left bank, False if on right bank
        self.boat_on_left: bool = boat_on_left

    def copy(self) -> 'PuzzleState':
        return PuzzleState(set(self.left_bank), set(self.right_bank), self.boat_on_left)

    def is_completed(self) -> bool:
        # Puzzle is completed if all items are on the right bank
        return len(self.left_bank) == 0

    def apply_move(self, move: 'Move') -> 'PuzzleState':
        # Returns a new PuzzleState after applying the move
        new_state = self.copy()
        if self.boat_on_left:
            # Boat currently on left bank
            if move.source != 'left' or move.destination != 'right':
                raise ValueError('Invalid move: boat on left but move source/destination mismatch')
            if move.item not in new_state.left_bank:
                raise ValueError(f'Item {move.item} not on left bank to move')
            new_state.left_bank.remove(move.item)
            new_state.right_bank.add(move.item)
            new_state.boat_on_left = False
        else:
            # Boat currently on right bank
            if move.source != 'right' or move.destination != 'left':
                raise ValueError('Invalid move: boat on right but move source/destination mismatch')
            if move.item not in new_state.right_bank:
                raise ValueError(f'Item {move.item} not on right bank to move')
            new_state.right_bank.remove(move.item)
            new_state.left_bank.add(move.item)
            new_state.boat_on_left = True
        return new_state

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, PuzzleState):
            return False
        return (self.left_bank == other.left_bank and
                self.right_bank == other.right_bank and
                self.boat_on_left == other.boat_on_left)

    def __hash__(self) -> int:
        return hash((frozenset(self.left_bank), frozenset(self.right_bank), self.boat_on_left))

    def __repr__(self) -> str:
        return (f'PuzzleState(left_bank={sorted(self.left_bank)}, '
                f'right_bank={sorted(self.right_bank)}, boat_on_left={self.boat_on_left})')
