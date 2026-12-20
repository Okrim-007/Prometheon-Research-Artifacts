from dataclasses import dataclass
from typing import Optional
from puzzle_state import PuzzleState
from move import Move

@dataclass
class ReasoningRequest:
    current_state: PuzzleState

@dataclass
class ReasoningResponse:
    next_move: Optional[Move]
    message: str

# Simulated reasoning system for demonstration
# In real use, this would communicate with an external solver

def send_reasoning_request(request: ReasoningRequest) -> ReasoningResponse:
    # Simple heuristic: try to move farmer alone or with one item to the other bank
    current = request.current_state
    source_bank = current.left_bank if current.boat_position == 'left' else current.right_bank
    dest_bank = current.right_bank if current.boat_position == 'left' else current.left_bank
    source_name = current.boat_position
    dest_name = 'right' if source_name == 'left' else 'left'

    # Try moving farmer alone
    try:
        new_state = current.move('farmer')
        return ReasoningResponse(
            next_move=Move('farmer', source_name, dest_name),
            message='Moving farmer alone'
        )
    except Exception:
        pass

    # Try moving farmer with each item
    for item in source_bank:
        if item == 'farmer':
            continue
        try:
            new_state = current.move(item)
            return ReasoningResponse(
                next_move=Move(item, source_name, dest_name),
                message=f'Moving farmer with {item}'
            )
        except Exception:
            continue

    return ReasoningResponse(next_move=None, message='No valid moves found')
