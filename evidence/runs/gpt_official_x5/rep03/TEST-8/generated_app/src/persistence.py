from puzzle_state import PuzzleState
from move import Move
from typing import Optional
import json
import os

_state_log_path = 'puzzle_state_log.json'
_move_log_path = 'puzzle_move_log.json'

_state_history = []  # type: list[PuzzleState]
_move_history = []   # type: list[Move]


def save_state(state: PuzzleState) -> None:
    _state_history.append(state)
    _log_state_to_file(state)


def load_state() -> Optional[PuzzleState]:
    if _state_history:
        return _state_history[-1]
    return None


def log_move(move: Move) -> None:
    _move_history.append(move)
    _log_move_to_file(move)


def _log_state_to_file(state: PuzzleState) -> None:
    entry = {
        'left_bank': sorted(state.left_bank),
        'right_bank': sorted(state.right_bank),
        'boat_position': state.boat_position
    }
    _append_json_line(_state_log_path, entry)


def _log_move_to_file(move: Move) -> None:
    entry = {
        'item': move.item,
        'from_bank': move.from_bank,
        'to_bank': move.to_bank
    }
    _append_json_line(_move_log_path, entry)


def _append_json_line(path: str, entry: dict) -> None:
    try:
        with open(path, 'a', encoding='utf-8') as f:
            f.write(json.dumps(entry) + '\n')
    except Exception:
        pass
