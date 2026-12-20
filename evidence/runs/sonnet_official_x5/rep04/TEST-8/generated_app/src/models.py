from dataclasses import dataclass, field
from typing import List, Optional
from enum import Enum


class Entity(Enum):
    FARMER = "farmer"
    WOLF = "wolf"
    GOAT = "goat"
    CABBAGE = "cabbage"


class Bank(Enum):
    LEFT = "left"
    RIGHT = "right"


@dataclass
class PuzzleState:
    left_bank: List[Entity]
    right_bank: List[Entity]
    boat_position: Bank
    move_count: int = 0

    def copy(self) -> 'PuzzleState':
        return PuzzleState(
            left_bank=self.left_bank.copy(),
            right_bank=self.right_bank.copy(),
            boat_position=self.boat_position,
            move_count=self.move_count
        )


@dataclass
class Move:
    passenger: Optional[Entity]
    from_bank: Bank
    to_bank: Bank

    def __str__(self) -> str:
        if self.passenger:
            return f"Farmer takes {self.passenger.value} from {self.from_bank.value} to {self.to_bank.value}"
        return f"Farmer travels alone from {self.from_bank.value} to {self.to_bank.value}"


@dataclass
class Solution:
    moves: List[Move] = field(default_factory=list)
    states: List[PuzzleState] = field(default_factory=list)
    success: bool = False


@dataclass
class ReasoningRequest:
    current_state: PuzzleState
    available_moves: List[Move]
    previous_states: List[PuzzleState]


@dataclass
class ReasoningResponse:
    recommended_move: Optional[Move]
    reasoning: str
    confidence: float = 0.0
