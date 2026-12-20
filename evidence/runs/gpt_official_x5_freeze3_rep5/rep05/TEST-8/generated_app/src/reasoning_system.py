from typing import Optional, List
from src.puzzle_state import PuzzleState
from src.move import Move

class ReasoningSystem:
    def __init__(self):
        # No external engine, simulate reasoning internally
        pass

    def is_move_valid(self, state: PuzzleState, move: Move) -> bool:
        # Validate move according to puzzle rules
        # Puzzle: Farmer, wolf, goat, cabbage
        # Rules:
        # - Boat can carry only one item or farmer alone
        # - Wolf cannot be left alone with goat
        # - Goat cannot be left alone with cabbage
        # - Farmer must be on the boat

        # Check source and destination banks
        if move.source_bank == move.destination_bank:
            return False

        # Check boat position matches source bank
        if (state.boat_on_left and move.source_bank != 'left') or (not state.boat_on_left and move.source_bank != 'right'):
            return False

        # Check item is on source bank
        source_items = state.left_bank if move.source_bank == 'left' else state.right_bank
        if move.item != 'farmer' and move.item not in source_items:
            return False

        # Farmer must be on the boat (always)
        # We assume farmer moves with the item or alone
        # So if item is not farmer, farmer must be on source bank
        if 'farmer' not in source_items and move.item != 'farmer':
            return False

        # Simulate the move
        new_left = state.left_bank.copy()
        new_right = state.right_bank.copy()
        boat_to_left = move.destination_bank == 'left'

        # Remove item from source
        if move.item != 'farmer':
            if move.source_bank == 'left':
                new_left.remove(move.item)
            else:
                new_right.remove(move.item)

        # Farmer moves
        if move.source_bank == 'left':
            new_left.remove('farmer')
        else:
            new_right.remove('farmer')

        # Add item to destination
        if move.item != 'farmer':
            if move.destination_bank == 'left':
                new_left.append(move.item)
            else:
                new_right.append(move.item)

        # Add farmer to destination
        if move.destination_bank == 'left':
            new_left.append('farmer')
        else:
            new_right.append('farmer')

        # Check constraints on both banks
        def invalid_bank(bank: List[str]) -> bool:
            if 'farmer' not in bank:
                if 'wolf' in bank and 'goat' in bank:
                    return True
                if 'goat' in bank and 'cabbage' in bank:
                    return True
            return False

        if invalid_bank(new_left) or invalid_bank(new_right):
            return False

        return True

    def suggest_next_moves(self, state: PuzzleState) -> List[Move]:
        # Suggest all valid moves from current state
        current_bank = state.left_bank if state.boat_on_left else state.right_bank
        source_bank = 'left' if state.boat_on_left else 'right'
        destination_bank = 'right' if state.boat_on_left else 'left'

        candidates = ['farmer'] + [item for item in current_bank if item != 'farmer']
        moves = []
        for item in candidates:
            move = Move(item=item, source_bank=source_bank, destination_bank=destination_bank)
            if self.is_move_valid(state, move):
                moves.append(move)
        return moves