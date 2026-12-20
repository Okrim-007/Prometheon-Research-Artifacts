"""Core puzzle state representation and validation logic."""
from dataclasses import dataclass
from typing import Literal

Location = Literal["left", "right"]
Entity = Literal["farmer", "wolf", "goat", "cabbage"]


@dataclass(frozen=True)
class PuzzleState:
    """Represents the current state of the river crossing puzzle."""
    farmer: Location
    wolf: Location
    goat: Location
    cabbage: Location

    def __hash__(self):
        return hash((self.farmer, self.wolf, self.goat, self.cabbage))


@dataclass(frozen=True)
class Move:
    """Represents a move in the puzzle."""
    passenger: Entity | None
    from_bank: Location
    to_bank: Location

    def __str__(self):
        if self.passenger:
            return f"Farmer takes {self.passenger} from {self.from_bank} to {self.to_bank}"
        return f"Farmer goes alone from {self.from_bank} to {self.to_bank}"


def validate_state(state: PuzzleState) -> bool:
    """Check if a puzzle state is valid (no forbidden combinations)."""
    # Wolf and goat cannot be alone together
    if state.wolf == state.goat and state.farmer != state.wolf:
        return False
    
    # Goat and cabbage cannot be alone together
    if state.goat == state.cabbage and state.farmer != state.goat:
        return False
    
    return True
