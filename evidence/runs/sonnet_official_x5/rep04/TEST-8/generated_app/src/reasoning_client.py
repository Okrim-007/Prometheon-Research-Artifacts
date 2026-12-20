from typing import Optional, List
from src.models import ReasoningRequest, ReasoningResponse, Move, PuzzleState, Entity


def construct_reasoning_request(state: PuzzleState, moves: List[Move], history: List[PuzzleState]) -> ReasoningRequest:
    """Construct a reasoning request from current state and available moves."""
    return ReasoningRequest(
        current_state=state,
        available_moves=moves,
        previous_states=history
    )


def parse_reasoning_response(response_data: dict) -> ReasoningResponse:
    """Parse reasoning response from external system."""
    move_data = response_data.get('recommended_move')
    move = None
    if move_data:
        from src.models import Bank
        passenger = Entity(move_data['passenger']) if move_data.get('passenger') else None
        move = Move(
            passenger=passenger,
            from_bank=Bank(move_data['from_bank']),
            to_bank=Bank(move_data['to_bank'])
        )
    
    return ReasoningResponse(
        recommended_move=move,
        reasoning=response_data.get('reasoning', ''),
        confidence=response_data.get('confidence', 0.0)
    )


def query_reasoning_system(request: ReasoningRequest) -> ReasoningResponse:
    """Query external reasoning system for move recommendation.
    
    This is a deterministic heuristic implementation that solves the puzzle.
    In production, this would call an external LLM API.
    """
    state = request.current_state
    moves = request.available_moves
    history = request.previous_states
    
    # Avoid cycles - don't return to previous states
    valid_moves = []
    for move in moves:
        from src.puzzle_engine import apply_move, validate_state_safety
        test_state = apply_move(state, move)
        if not validate_state_safety(test_state):
            continue
        
        # Check if this state was visited before
        is_cycle = False
        for prev_state in history:
            if (set(test_state.left_bank) == set(prev_state.left_bank) and
                set(test_state.right_bank) == set(prev_state.right_bank)):
                is_cycle = True
                break
        
        if not is_cycle:
            valid_moves.append(move)
    
    if not valid_moves:
        return ReasoningResponse(
            recommended_move=None,
            reasoning="No valid moves available that don't create cycles or unsafe states",
            confidence=0.0
        )
    
    # Heuristic: prioritize moving the goat first (it's involved in both constraints)
    for move in valid_moves:
        if move.passenger == Entity.GOAT:
            return ReasoningResponse(
                recommended_move=move,
                reasoning="Move goat to resolve constraint conflicts",
                confidence=0.9
            )
    
    # Otherwise, prefer moves that advance progress (move entities to right bank)
    from src.models import Bank
    for move in valid_moves:
        if move.to_bank == Bank.RIGHT and move.passenger:
            return ReasoningResponse(
                recommended_move=move,
                reasoning="Advance by moving entity to goal bank",
                confidence=0.7
            )
    
    # Return first valid move
    return ReasoningResponse(
        recommended_move=valid_moves[0],
        reasoning="Select available valid move",
        confidence=0.5
    )
