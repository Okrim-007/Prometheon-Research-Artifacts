from src.entities import ReasoningRequest, ReasoningResponse, Move
from typing import List

# Simulate an external reasoning system by generating moves based on current state

def send_reasoning_request(request: ReasoningRequest) -> ReasoningResponse:
    # For demonstration, generate moves by appending suffixes to the state string
    base = request.current_state.state_str
    # Generate up to 3 dummy moves
    moves: List[Move] = []
    for i in range(1, 4):
        move_desc = f"Move {i} from {base}"
        moves.append(Move(description=move_desc))
    return ReasoningResponse(valid_moves=moves)
