from typing import List
from src.entities import PuzzleState, Move, ReasoningRequest, ReasoningResponse

class ReasoningClient:
    def __init__(self):
        # Initialize connection or config if needed
        pass

    def request_reasoning(self, request: ReasoningRequest) -> ReasoningResponse:
        # Dummy implementation: generate some moves based on state
        # Replace with actual reasoning logic or external call
        state = request.state
        # For demonstration, create moves that describe swapping tiles
        moves = [Move(description=f"Swap tile {t} with empty") for t in state.tiles if t != 0]
        # No solution steps provided in dummy
        return ReasoningResponse(valid_moves=moves, solution_steps=None)
