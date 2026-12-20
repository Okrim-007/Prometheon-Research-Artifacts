from src.puzzle_state import PuzzleState
from src.move import Move
from typing import Optional

class ReasoningClient:
    def __init__(self):
        # In a real implementation, this might connect to an external solver or AI.
        # Here, we simulate reasoning with a simple deterministic strategy.
        pass

    def get_next_move(self, state: PuzzleState) -> Optional[Move]:
        # Simple example logic for a classic puzzle (e.g., fox, goose, grain)
        # For demonstration, assume items: 'fox', 'goose', 'grain'
        # Boat can carry only one item at a time.
        # This is a naive solver for demonstration only.

        # If puzzle is completed, no next move
        if state.is_completed():
            return None

        # Determine boat position
        boat_side = 'left' if state.boat_on_left else 'right'
        other_side = 'right' if boat_side == 'left' else 'left'

        # Items on current boat side
        current_bank_items = state.left_bank if state.boat_on_left else state.right_bank

        # Try to move an item to the other side
        for item in sorted(current_bank_items):
            # For demonstration, just pick the first item
            return Move(item=item, source=boat_side, destination=other_side)

        # If no items to move, move boat alone (represented by item='none')
        # But our Move requires an item, so we simulate moving a dummy item 'none' if allowed
        # Here we do not support empty boat moves, so return None
        return None
