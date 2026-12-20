from src.entities import ReasoningRequest, ReasoningResponse, Move
from typing import Optional

# Simulated external reasoning system communication

def send_reasoning_request(request: ReasoningRequest) -> ReasoningResponse:
    # For demonstration, pick the first valid move if any
    if request.valid_moves:
        chosen = request.valid_moves[0]
        return ReasoningResponse(chosen_move=chosen, message="Move chosen by reasoning system.")
    else:
        return ReasoningResponse(chosen_move=None, message="No valid moves available.")
