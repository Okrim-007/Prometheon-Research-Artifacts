from reasoning_models import ReasoningRequest, ReasoningResponse
from move import Move
from puzzle_state import PuzzleState
from typing import List

# This is a stub for the external reasoning system.
# For demonstration, we implement a simple logic for the classic "Wolf, Goat, Cabbage" puzzle.

# Items in the puzzle
ITEMS = {"wolf", "goat", "cabbage"}

# Unsafe pairs if left alone on a bank without the farmer (boat)
UNSAFE_PAIRS = [
    ("wolf", "goat"),
    ("goat", "cabbage")
]


def is_safe(bank: set[str]) -> bool:
    for a, b in UNSAFE_PAIRS:
        if a in bank and b in bank:
            return False
    return True


def send_reasoning_request(request: ReasoningRequest) -> ReasoningResponse:
    state = request.current_state
    current_bank = state.left_bank if state.boat_position == "left" else state.right_bank
    other_bank = state.right_bank if state.boat_position == "left" else state.left_bank
    valid_moves: List[Move] = []

    # The boat can carry one item or go alone
    # Possible moves: move one item from current bank to other bank or move alone

    # Move alone
    # Check if resulting state is safe
    new_left = set(state.left_bank)
    new_right = set(state.right_bank)
    new_boat_pos = "right" if state.boat_position == "left" else "left"

    if state.boat_position == "left":
        # boat moves alone to right
        if is_safe(new_left) and is_safe(new_right):
            valid_moves.append(Move(item="none", source_bank="left", destination_bank="right"))
    else:
        # boat moves alone to left
        if is_safe(new_left) and is_safe(new_right):
            valid_moves.append(Move(item="none", source_bank="right", destination_bank="left"))

    # Move each item
    for item in current_bank:
        new_left = set(state.left_bank)
        new_right = set(state.right_bank)
        if state.boat_position == "left":
            new_left.remove(item)
            new_right.add(item)
            new_boat_pos = "right"
        else:
            new_right.remove(item)
            new_left.add(item)
            new_boat_pos = "left"

        if is_safe(new_left) and is_safe(new_right):
            valid_moves.append(Move(item=item, source_bank=state.boat_position, destination_bank=new_boat_pos))

    return ReasoningResponse(valid_moves=valid_moves)
