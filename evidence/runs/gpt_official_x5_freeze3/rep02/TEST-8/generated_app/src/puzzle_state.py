from typing import Set

class PuzzleState:
    def __init__(self, left_bank: Set[str], right_bank: Set[str], boat_position: str):
        self.left_bank = set(left_bank)
        self.right_bank = set(right_bank)
        self.boat_position = boat_position  # 'left' or 'right'

    def is_valid(self) -> bool:
        # Example constraints for classic puzzle (e.g. wolf, goat, cabbage):
        # If wolf and goat alone on one bank without farmer, wolf eats goat
        # If goat and cabbage alone on one bank without farmer, goat eats cabbage
        # Here we assume farmer is represented by 'farmer' in the set
        for bank in [self.left_bank, self.right_bank]:
            if 'farmer' not in bank:
                if 'wolf' in bank and 'goat' in bank:
                    return False
                if 'goat' in bank and 'cabbage' in bank:
                    return False
        return True

    def move(self, item: str) -> 'PuzzleState':
        # Move the boat and optionally one item from one bank to the other
        if self.boat_position == 'left':
            source = self.left_bank.copy()
            dest = self.right_bank.copy()
            new_boat_pos = 'right'
        else:
            source = self.right_bank.copy()
            dest = self.left_bank.copy()
            new_boat_pos = 'left'

        # Farmer must always be on the boat
        if 'farmer' not in source:
            raise ValueError('Farmer must be on the boat to move')

        # Move farmer
        source.remove('farmer')
        dest.add('farmer')

        # Move item if not None and not farmer
        if item != 'farmer':
            if item is not None:
                if item not in source:
                    raise ValueError(f'Item {item} not on the source bank')
                source.remove(item)
                dest.add(item)

        if self.boat_position == 'left':
            new_left = source
            new_right = dest
        else:
            new_left = dest
            new_right = source

        new_state = PuzzleState(new_left, new_right, new_boat_pos)
        if not new_state.is_valid():
            raise ValueError('Invalid state after move')
        return new_state

    def is_goal(self) -> bool:
        # Goal: all items except farmer on right bank
        # Farmer can be anywhere (usually right bank)
        # For simplicity, assume initial items are wolf, goat, cabbage, farmer
        expected_items = {'wolf', 'goat', 'cabbage'}
        return expected_items.issubset(self.right_bank)

    def __eq__(self, other) -> bool:
        if not isinstance(other, PuzzleState):
            return False
        return (self.left_bank == other.left_bank and
                self.right_bank == other.right_bank and
                self.boat_position == other.boat_position)

    def __hash__(self) -> int:
        return hash((frozenset(self.left_bank), frozenset(self.right_bank), self.boat_position))

    def __str__(self) -> str:
        return (f'Left bank: {sorted(self.left_bank)}\n'
                f'Right bank: {sorted(self.right_bank)}\n'
                f'Boat position: {self.boat_position}')
