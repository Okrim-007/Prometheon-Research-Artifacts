import json
from typing import Optional
from src.puzzle_state import PuzzleState
from src.solution_sequence import SolutionSequence
from src.move import Move

STATE_FILE = 'puzzle_state.json'
MOVES_FILE = 'moves_history.json'


def save_state(state: PuzzleState, solution: SolutionSequence) -> None:
    # Save puzzle state
    state_data = {
        'left_bank': sorted(state.left_bank),
        'right_bank': sorted(state.right_bank),
        'boat_on_left': state.boat_on_left
    }
    with open(STATE_FILE, 'w', encoding='utf-8') as f:
        json.dump(state_data, f, indent=2)

    # Save moves history
    moves_data = [
        {'item': move.item, 'source': move.source, 'destination': move.destination}
        for move in solution.moves
    ]
    with open(MOVES_FILE, 'w', encoding='utf-8') as f:
        json.dump(moves_data, f, indent=2)


def load_state() -> tuple[Optional[PuzzleState], Optional[SolutionSequence]]:
    try:
        with open(STATE_FILE, 'r', encoding='utf-8') as f:
            state_data = json.load(f)
        state = PuzzleState(
            left_bank=set(state_data['left_bank']),
            right_bank=set(state_data['right_bank']),
            boat_on_left=state_data['boat_on_left']
        )
    except (FileNotFoundError, KeyError, json.JSONDecodeError):
        state = None

    try:
        with open(MOVES_FILE, 'r', encoding='utf-8') as f:
            moves_data = json.load(f)
        solution = SolutionSequence()
        for m in moves_data:
            move = Move(item=m['item'], source=m['source'], destination=m['destination'])
            solution.add_move(move)
    except (FileNotFoundError, KeyError, json.JSONDecodeError):
        solution = None

    return state, solution
