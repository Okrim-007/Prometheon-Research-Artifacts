"""Orchestrates puzzle solving by querying external reasoner and validating solutions."""
from typing import List, Tuple, Optional
from src.puzzle_state import PuzzleState, Move, validate_move, is_goal_state
from src.reasoner_client import (
    ReasoningRequest,
    ReasoningResponse,
    query_external_reasoner
)


def solve_puzzle(
    state: PuzzleState,
    reasoner_endpoint: str,
    timeout: int = 30
) -> Tuple[bool, List[Move], str, Optional[str]]:
    """Solve a puzzle by querying the external reasoner.
    
    Args:
        state: Initial puzzle state
        reasoner_endpoint: URL of the reasoning service
        timeout: Request timeout in seconds
    
    Returns:
        Tuple of (success, moves, reasoning, error_message)
    """
    # Create reasoning request
    request = ReasoningRequest(
        puzzle_state=state.to_dict(),
        puzzle_type=state.puzzle_type,
        context="Solve this puzzle by providing a sequence of valid moves."
    )
    
    # Query external reasoner
    response = query_external_reasoner(reasoner_endpoint, request, timeout)
    
    if not response.success:
        return False, [], "", response.error
    
    # Parse moves from response
    try:
        moves = [Move.from_dict(m) for m in response.moves]
    except Exception as e:
        return False, [], response.reasoning, f"Failed to parse moves: {str(e)}"
    
    # Validate the solution
    is_valid, validation_error = validate_solution(state, moves)
    
    if not is_valid:
        return False, moves, response.reasoning, validation_error
    
    return True, moves, response.reasoning, None


def validate_solution(state: PuzzleState, moves: List[Move]) -> Tuple[bool, Optional[str]]:
    """Validate that a sequence of moves solves the puzzle.
    
    Args:
        state: Initial puzzle state
        moves: Sequence of moves to validate
    
    Returns:
        Tuple of (is_valid, error_message)
    """
    if not moves:
        return False, "No moves provided"
    
    current_state = state.copy()
    
    # Validate each move and apply it
    for i, move in enumerate(moves):
        is_valid, error = validate_move(current_state, move)
        
        if not is_valid:
            return False, f"Move {i+1} is invalid: {error}"
        
        current_state = current_state.apply_move(move)
    
    # Check if final state is goal state
    if not is_goal_state(current_state):
        return False, "Final state is not a goal state"
    
    return True, None
