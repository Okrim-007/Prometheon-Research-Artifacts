"""Main solution orchestration loop coordinating puzzle engine, reasoning client, and persistence."""
from typing import List, Set, Tuple
from src.models import Solution, Move, PuzzleState
from src.puzzle_engine import (
    initialize_puzzle,
    generate_valid_moves,
    apply_move,
    is_goal_state
)
from src.reasoning_client import (
    construct_reasoning_request,
    query_reasoning_system,
    parse_reasoning_response
)
from src.persistence import initialize_database, persist_solution, persist_move


MAX_ITERATIONS = 100


def solve_puzzle() -> Solution:
    """Solve the puzzle using reasoning system guidance."""
    initialize_database()
    
    state = initialize_puzzle()
    move_history: List[Move] = []
    visited_states: Set[Tuple] = set()
    
    iteration = 0
    solution_id = None
    
    while iteration < MAX_ITERATIONS:
        iteration += 1
        
        # Check if goal reached
        if is_goal_state(state):
            solution = Solution(
                moves=move_history,
                final_state=state,
                success=True,
                total_moves=len(move_history)
            )
            solution_id = persist_solution(solution)
            return solution
        
        # Generate valid moves
        valid_moves = generate_valid_moves(state)
        
        if not valid_moves:
            # Dead end
            solution = Solution(
                moves=move_history,
                final_state=state,
                success=False,
                total_moves=len(move_history)
            )
            persist_solution(solution)
            return solution
        
        # Filter out moves that lead to visited states
        unvisited_moves = []
        for move in valid_moves:
            test_state = apply_move(state, move)
            state_tuple = (
                frozenset(test_state.left_bank),
                frozenset(test_state.right_bank),
                test_state.boat_position
            )
            if state_tuple not in visited_states:
                unvisited_moves.append(move)
        
        if not unvisited_moves:
            # All moves lead to visited states
            solution = Solution(
                moves=move_history,
                final_state=state,
                success=False,
                total_moves=len(move_history)
            )
            persist_solution(solution)
            return solution
        
        # Query reasoning system
        request = construct_reasoning_request(state, unvisited_moves, move_history)
        response = query_reasoning_system(request)
        selected_move = parse_reasoning_response(response, unvisited_moves)
        
        if not selected_move:
            # Fallback to first unvisited move
            selected_move = unvisited_moves[0]
            response.reasoning = "Fallback: selected first unvisited move"
        
        # Apply move
        state = apply_move(state, selected_move)
        move_history.append(selected_move)
        
        # Mark state as visited
        state_tuple = (
            frozenset(state.left_bank),
            frozenset(state.right_bank),
            state.boat_position
        )
        visited_states.add(state_tuple)
        
        # Persist move if we have a solution_id (we'll create it on first move)
        if solution_id is None:
            # Create a temporary solution record
            temp_solution = Solution(
                moves=move_history,
                final_state=state,
                success=False,
                total_moves=len(move_history)
            )
            solution_id = persist_solution(temp_solution)
        
        persist_move(solution_id, selected_move, response.reasoning)
    
    # Max iterations reached
    solution = Solution(
        moves=move_history,
        final_state=state,
        success=False,
        total_moves=len(move_history)
    )
    persist_solution(solution)
    return solution
