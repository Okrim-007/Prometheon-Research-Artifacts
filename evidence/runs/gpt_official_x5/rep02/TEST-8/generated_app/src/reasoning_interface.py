from typing import List
from dataclasses import dataclass
from puzzle_state import PuzzleState
from move import Move

@dataclass
class ReasoningRequest:
    state: PuzzleState

@dataclass
class ReasoningResponse:
    valid_moves: List[Move]
    solution_sequence: List[Move]

# For demonstration, a simple internal solver is implemented here
# In real use, this would communicate with an external reasoning system

def send_reasoning_request(request: ReasoningRequest) -> ReasoningResponse:
    # This is a stub implementation of the reasoning system
    # It returns a precomputed solution sequence for the classic puzzle

    # Classic puzzle items
    items = ['wolf', 'goat', 'cabbage']

    # Predefined solution sequence for the wolf-goat-cabbage puzzle
    solution_sequence = [
        Move('goat', 'left', 'right'),
        Move('', 'right', 'left'),  # empty return
        Move('wolf', 'left', 'right'),
        Move('goat', 'right', 'left'),
        Move('cabbage', 'left', 'right'),
        Move('', 'right', 'left'),  # empty return
        Move('goat', 'left', 'right')
    ]

    # Determine valid moves from current state
    valid_moves = []
    current_bank = request.state.boat_position
    other_bank = 'right' if current_bank == 'left' else 'left'
    items_on_current = request.state.get_items_on_bank(current_bank)

    # The boat can move empty or with one item
    valid_moves.append(Move('', current_bank, other_bank))  # empty move
    for item in items_on_current:
        valid_moves.append(Move(item, current_bank, other_bank))

    return ReasoningResponse(valid_moves=valid_moves, solution_sequence=solution_sequence)
