import json
from typing import Optional
from puzzle_state import PuzzleState

STATE_FILE = 'puzzle_state.json'


def save_state(state: PuzzleState) -> None:
    data = {
        'left_bank': sorted(state.left_bank),
        'right_bank': sorted(state.right_bank),
        'boat_on_left': state.boat_on_left
    }
    with open(STATE_FILE, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2)


def load_state() -> Optional[PuzzleState]:
    try:
        with open(STATE_FILE, 'r', encoding='utf-8') as f:
            data = json.load(f)
        left_bank = set(data['left_bank'])
        right_bank = set(data['right_bank'])
        boat_on_left = data['boat_on_left']
        return PuzzleState(left_bank, right_bank, boat_on_left)
    except (FileNotFoundError, KeyError, json.JSONDecodeError):
        return None
