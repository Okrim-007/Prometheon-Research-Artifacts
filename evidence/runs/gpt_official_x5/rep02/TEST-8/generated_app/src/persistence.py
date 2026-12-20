from puzzle_state import PuzzleState
from move import Move

LOG_FILE = 'puzzle_log.txt'


def log_state(state: PuzzleState) -> None:
    with open(LOG_FILE, 'a', encoding='utf-8') as f:
        f.write(f"STATE: {repr(state)}\n")


def log_move(move: Move) -> None:
    with open(LOG_FILE, 'a', encoding='utf-8') as f:
        f.write(f"MOVE: {repr(move)}\n")
