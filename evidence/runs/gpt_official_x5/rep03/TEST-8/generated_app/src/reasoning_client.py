from reasoning_models import ReasoningRequest, ReasoningResponse
from move import Move
from puzzle_state import PuzzleState
from typing import List

# Simulated external reasoning system interaction

def send_reasoning_request(request: ReasoningRequest) -> ReasoningResponse:
    # For demonstration, implement a simple logic for the classic puzzle:
    # Items: wolf, goat, cabbage
    # Rules: wolf cannot be left alone with goat, goat cannot be left alone with cabbage

    current = request.current_state
    left = current.left_bank
    right = current.right_bank
    boat = current.boat_position

    items = ['wolf', 'goat', 'cabbage']

    # Determine possible moves: boat can carry one item or go empty
    # Boat moves from current.boat_position to the other side
    from_bank = boat
    to_bank = 'right' if boat == 'left' else 'left'

    # Generate candidate moves
    candidates: List[Move] = []

    # Boat can move empty
    candidates.append(Move(item=None, from_bank=from_bank, to_bank=to_bank))

    # Boat can move one item from from_bank
    bank_items = left if from_bank == 'left' else right
    for item in bank_items:
        candidates.append(Move(item=item, from_bank=from_bank, to_bank=to_bank))

    # Validate moves and pick the first valid one
    for move in candidates:
        new_left = set(left)
        new_right = set(right)

        # Move the boat
        new_boat = to_bank

        # Move item if any
        if move.item is not None:
            if move.from_bank == 'left':
                new_left.remove(move.item)
                new_right.add(move.item)
            else:
                new_right.remove(move.item)
                new_left.add(move.item)

        # Check constraints
        if not _is_valid_state(new_left, new_right):
            continue

        # Valid move found
        return ReasoningResponse(moves=[move])

    # If no valid moves, return empty moves
    return ReasoningResponse(moves=[])


def _is_valid_state(left: set[str], right: set[str]) -> bool:
    # Wolf and goat alone on one bank without boat is invalid
    # Goat and cabbage alone on one bank without boat is invalid
    # Since boat position is unknown here, assume boat is on the other bank
    # So check both banks for invalid pairs

    def invalid(bank: set[str]) -> bool:
        if 'wolf' in bank and 'goat' in bank and 'cabbage' not in bank:
            # wolf and goat alone
            return True
        if 'goat' in bank and 'cabbage' in bank and 'wolf' not in bank:
            # goat and cabbage alone
            return True
        return False

    # Actually, the boat is on one bank, so the bank with the boat is safe
    # But since we don't know boat position here, we check both banks
    # The reasoning client only returns moves that do not violate constraints

    # For simplicity, assume boat is on the bank that changed (the to_bank)
    # So check the other bank for invalid pairs

    # This is a simplification for demonstration

    # Check left bank
    if invalid(left):
        return False
    # Check right bank
    if invalid(right):
        return False

    return True
