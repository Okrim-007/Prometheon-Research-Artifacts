from typing import List, Optional
from puzzle_state import PuzzleState
from move import Move

class ReasoningRequest:
    def __init__(self, current_state: PuzzleState, goal_state: Optional[PuzzleState] = None):
        self.current_state = current_state
        self.goal_state = goal_state

class ReasoningResponse:
    def __init__(self, valid_moves: List[Move], solution_sequence: Optional[List[Move]] = None):
        self.valid_moves = valid_moves
        self.solution_sequence = solution_sequence

class ReasoningClient:
    def __init__(self):
        # In a real implementation, this might connect to an external solver
        pass

    def get_valid_moves(self, request: ReasoningRequest) -> ReasoningResponse:
        # For demonstration, generate moves for each item on the current boat side
        items = request.current_state.items_on_current_bank()
        valid_moves = [Move(item) for item in items]
        return ReasoningResponse(valid_moves=valid_moves)

    def get_solution(self, request: ReasoningRequest) -> ReasoningResponse:
        # Dummy implementation: no solution
        return ReasoningResponse(valid_moves=[], solution_sequence=None)
