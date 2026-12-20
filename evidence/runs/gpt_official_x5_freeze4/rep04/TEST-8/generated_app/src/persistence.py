from typing import List, Optional
from puzzle_state import Move

class PuzzleHistory:
    def __init__(self):
        self.moves: List[Move] = []

    def add_move(self, move: Move) -> None:
        self.moves.append(move)

    def get_moves(self) -> List[Move]:
        return self.moves[:]

    def clear(self) -> None:
        self.moves.clear()

# Optional file logging

import os
import json

HISTORY_FILE = 'puzzle_history.json'

def log_move(move: Move) -> None:
    entry = {'from_pos': move.from_pos, 'to_pos': move.to_pos}
    if os.path.exists(HISTORY_FILE):
        with open(HISTORY_FILE, 'r', encoding='utf-8') as f:
            data = json.load(f)
    else:
        data = []
    data.append(entry)
    with open(HISTORY_FILE, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2)


def load_history() -> List[Move]:
    if not os.path.exists(HISTORY_FILE):
        return []
    with open(HISTORY_FILE, 'r', encoding='utf-8') as f:
        data = json.load(f)
    moves = []
    for entry in data:
        move = Move(tuple(entry['from_pos']), tuple(entry['to_pos']))
        moves.append(move)
    return moves
