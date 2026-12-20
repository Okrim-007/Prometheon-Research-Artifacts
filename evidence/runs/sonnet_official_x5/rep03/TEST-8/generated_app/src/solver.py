"""Orchestrates puzzle solving by querying external reasoner and validating solutions."""
from typing import List, Tuple, Optional
from src.puzzle_state import PuzzleState, Move, validate_move, is_goal_state
from src.reasoner_client import ReasoningRequest, ReasoningResponse, query_external_reasoner
from src.config import PUZZLE_CONSTRAINTS


def solve_puzzle(initial_state: PuzzleState, timeout: int = None) -> Tuple[bool, Optional[List[Move]], str]:
    """Solve a puzzle by querying the external reasoner.
    
    Returns:
        (success, moves, reasoning)
    """
    if timeout is None:
        timeout = PUZZLE_CONSTRAINTS['timeout_seconds']
    
    request = ReasoningRequest(
        puzzle_state=initial_state.to_dict(),
        query_type='solve',
        context={
            'max_moves': PUZZLE_CONSTRAINTS['max_moves'],
            'constraints': PUZZLE_CONSTRAINTS
        }
    )
    
    response = query_external_reasoner(request, timeout=timeout)
    
    if not response.success:
        return False, None, response.reasoning
    
    if response.solution is None:
        return False, None, "No solution provided in response"
    
    try:
        moves = [Move.from_dict(m) for m in response.solution]
    except (KeyError, TypeError, ValueError) as e:
        return False, None, f"Invalid solution format: {str(e)}"
    
    is_valid, validation_message = validate_solution(initial_state, moves)
    
    if not is_valid:
        return False, moves, f"Solution validation failed: {validation_message}"
    
    return True, moves, response.reasoning


def validate_solution(initial_state: PuzzleState, moves: List[Move]) -> Tuple[bool, str]:
    """Validate that a sequence of moves solves the puzzle.
    
    Returns:
        (is_valid, message)
    """
    if len(moves) > PUZZLE_CONSTRAINTS['max_moves']:
        return False, f"Solution exceeds maximum moves ({PUZZLE_CONSTRAINTS['max_moves']})"
    
    if len(moves) == 0:
        return False, "Solution contains no moves"
    
    current_state = initial_state.copy()
    
    for i, move in enumerate(moves):
        is_valid, message = validate_move(current_state, move)
        
        if not is_valid:
            return False, f"Move {i + 1} is invalid: {message}"
        
        current_state = current_state.apply_move(move)
    
    if not is_goal_state(current_state):
        return False, "Final state is not the goal state"
    
    return True, "Solution is valid"
