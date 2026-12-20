"""Interface to external LLM-based reasoning system for move selection guidance."""
import json
from typing import Optional, List, Dict
from src.models import ReasoningRequest, ReasoningResponse, PuzzleState, Move


def construct_reasoning_request(state: PuzzleState, valid_moves: List[Move], move_history: List[Move]) -> ReasoningRequest:
    """Construct a reasoning request from the current state and moves."""
    state_dict = {
        'left_bank': list(state.left_bank),
        'right_bank': list(state.right_bank),
        'boat_position': state.boat_position,
        'move_number': state.move_number
    }
    
    moves_dict = [
        {
            'items': list(move.items),
            'from_bank': move.from_bank,
            'to_bank': move.to_bank
        }
        for move in valid_moves
    ]
    
    history_dict = [
        {
            'items': list(move.items),
            'from_bank': move.from_bank,
            'to_bank': move.to_bank,
            'move_number': move.move_number
        }
        for move in move_history
    ]
    
    return ReasoningRequest(
        current_state=state_dict,
        valid_moves=moves_dict,
        move_history=history_dict
    )


def query_reasoning_system(request: ReasoningRequest) -> ReasoningResponse:
    """Query the reasoning system for move selection.
    
    This is a simplified implementation that uses heuristic logic
    instead of an external LLM, as we don't have actual LLM access.
    """
    # Simple heuristic: prioritize moving the goat first, then others
    priority = ['goat', 'wolf', 'cabbage']
    
    selected = None
    reasoning = "Using heuristic: "
    
    # Try to find a move that takes a priority item
    for item in priority:
        for move in request.valid_moves:
            if item in move['items']:
                selected = move
                reasoning += f"Moving {item} to progress toward goal."
                break
        if selected:
            break
    
    # If no priority item move found, take the first valid move
    if not selected and request.valid_moves:
        selected = request.valid_moves[0]
        reasoning += "Taking first available move."
    
    return ReasoningResponse(
        selected_move=selected,
        reasoning=reasoning
    )


def parse_reasoning_response(response: ReasoningResponse, valid_moves: List[Move]) -> Optional[Move]:
    """Parse the reasoning response and return the corresponding Move object."""
    if not response.selected_move:
        return None
    
    selected_dict = response.selected_move
    
    # Find the matching move from valid_moves
    for move in valid_moves:
        if (set(selected_dict['items']) == move.items and
            selected_dict['from_bank'] == move.from_bank and
            selected_dict['to_bank'] == move.to_bank):
            return move
    
    return None
