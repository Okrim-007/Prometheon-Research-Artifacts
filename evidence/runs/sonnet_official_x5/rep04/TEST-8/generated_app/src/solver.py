from typing import List, Optional
from src.models import Solution, PuzzleState, Move
from src.puzzle_engine import (
    initialize_puzzle,
    generate_valid_moves,
    apply_move,
    validate_state_safety,
    is_goal_state
)
from src.reasoning_client import (
    construct_reasoning_request,
    query_reasoning_system
)
from src.persistence import initialize_database, persist_solution, persist_move


def solve_puzzle(max_moves: int = 50) -> Solution:
    """Orchestrate the puzzle solving process.
    
    Args:
        max_moves: Maximum number of moves to attempt before giving up
        
    Returns:
        Solution object containing the sequence of moves and states
    """
    initialize_database()
    
    solution = Solution()
    current_state = initialize_puzzle()
    solution.states.append(current_state.copy())
    
    state_history = [current_state.copy()]
    
    for _ in range(max_moves):
        # Check if goal is reached
        if is_goal_state(current_state):
            solution.success = True
            break
        
        # Generate valid moves
        available_moves = generate_valid_moves(current_state)
        if not available_moves:
            break
        
        # Query reasoning system for move recommendation
        request = construct_reasoning_request(current_state, available_moves, state_history)
        response = query_reasoning_system(request)
        
        if not response.recommended_move:
            break
        
        # Apply the recommended move
        move = response.recommended_move
        new_state = apply_move(current_state, move)
        
        # Validate safety
        if not validate_state_safety(new_state):
            break
        
        # Record move and state
        solution.moves.append(move)
        solution.states.append(new_state.copy())
        state_history.append(new_state.copy())
        
        current_state = new_state
    
    # Persist solution
    if solution.moves:
        solution_id = persist_solution(solution)
        for i, move in enumerate(solution.moves):
            persist_move(solution_id, i + 1, move)
    
    return solution
