import json
from typing import Optional
from src.models import PuzzleState

def save_puzzle_state(state: PuzzleState, filename: str) -> None:
    # Serialize PuzzleState to JSON and save to file
    with open(filename, 'w', encoding='utf-8') as f:
        json.dump(state.board, f)


def load_puzzle_state(filename: str) -> Optional[PuzzleState]:
    try:
        with open(filename, 'r', encoding='utf-8') as f:
            board = json.load(f)
        # Validate loaded board is a list of lists with optional ints
        if (isinstance(board, list) and all(isinstance(row, list) for row in board)):
            return PuzzleState(board=board)
        else:
            return None
    except FileNotFoundError:
        return None
