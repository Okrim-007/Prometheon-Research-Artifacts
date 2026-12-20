from dataclasses import dataclass
from typing import Set, Optional, List

@dataclass(frozen=True)
class Move:
    passenger: Optional[str]
    direction: str

    def __str__(self):
        if self.passenger:
            return f"Move {self.passenger} {self.direction}"
        return f"Move alone {self.direction}"

@dataclass
class PuzzleState:
    left_bank: Set[str]
    right_bank: Set[str]
    boat_position: str

    def copy(self):
        return PuzzleState(
            left_bank=self.left_bank.copy(),
            right_bank=self.right_bank.copy(),
            boat_position=self.boat_position
        )

    def to_dict(self):
        return {
            "left_bank": sorted(list(self.left_bank)),
            "right_bank": sorted(list(self.right_bank)),
            "boat_position": self.boat_position
        }

def is_safe(bank: Set[str]) -> bool:
    if "wolf" in bank and "goat" in bank and "farmer" not in bank:
        return False
    if "goat" in bank and "cabbage" in bank and "farmer" not in bank:
        return False
    return True

def validate_move(state: PuzzleState, move: Move) -> bool:
    if move.direction == "to_right" and state.boat_position != "left":
        return False
    if move.direction == "to_left" and state.boat_position != "right":
        return False

    current_bank = state.left_bank if state.boat_position == "left" else state.right_bank

    if "farmer" not in current_bank:
        return False

    if move.passenger and move.passenger not in current_bank:
        return False

    new_state = state.copy()
    if state.boat_position == "left":
        new_state.left_bank.remove("farmer")
        new_state.right_bank.add("farmer")
        if move.passenger:
            new_state.left_bank.remove(move.passenger)
            new_state.right_bank.add(move.passenger)
        new_state.boat_position = "right"
    else:
        new_state.right_bank.remove("farmer")
        new_state.left_bank.add("farmer")
        if move.passenger:
            new_state.right_bank.remove(move.passenger)
            new_state.left_bank.add(move.passenger)
        new_state.boat_position = "left"

    return is_safe(new_state.left_bank) and is_safe(new_state.right_bank)

def is_goal_state(state: PuzzleState) -> bool:
    return len(state.left_bank) == 0 and len(state.right_bank) == 4

def generate_valid_moves(state: PuzzleState) -> List[Move]:
    valid_moves = []
    current_bank = state.left_bank if state.boat_position == "left" else state.right_bank
    direction = "to_right" if state.boat_position == "left" else "to_left"

    move_alone = Move(passenger=None, direction=direction)
    if validate_move(state, move_alone):
        valid_moves.append(move_alone)

    for entity in current_bank:
        if entity != "farmer":
            move = Move(passenger=entity, direction=direction)
            if validate_move(state, move):
                valid_moves.append(move)

    return valid_moves