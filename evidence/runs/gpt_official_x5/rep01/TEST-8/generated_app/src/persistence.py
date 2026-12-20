import json
from typing import Optional
from puzzle_state import PuzzleState

def save_puzzle_state(state: PuzzleState, filename: str) -> None:
    data = {
        "left_bank": sorted(state.left_bank),
        "right_bank": sorted(state.right_bank),
        "boat_on_left": state.boat_on_left
    }
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)


def load_puzzle_state(filename: str) -> Optional[PuzzleState]:
    try:
        with open(filename, "r", encoding="utf-8") as f:
            data = json.load(f)
        left_bank = set(data.get("left_bank", []))
        right_bank = set(data.get("right_bank", []))
        boat_on_left = data.get("boat_on_left", True)
        return PuzzleState(left_bank, right_bank, boat_on_left)
    except (FileNotFoundError, json.JSONDecodeError):
        return None
