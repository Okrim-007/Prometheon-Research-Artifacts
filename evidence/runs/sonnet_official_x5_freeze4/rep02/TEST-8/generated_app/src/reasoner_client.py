import json
from typing import Optional, List, Dict, Any
from src.models import PuzzleState, Move

try:
    import requests
    REQUESTS_AVAILABLE = True
except ImportError:
    REQUESTS_AVAILABLE = False


class ReasonerClient:
    """Client for interfacing with external LLM reasoning system."""
    
    def __init__(self, api_endpoint: str, timeout: int = 30):
        self.api_endpoint = api_endpoint
        self.timeout = timeout
        
    def query_reasoner(self, state: PuzzleState, valid_moves: List[Move]) -> Optional[Move]:
        """Query reasoner for move recommendation."""
        if not REQUESTS_AVAILABLE:
            # Fallback: return first valid move if requests not available
            return valid_moves[0] if valid_moves else None
        
        prompt = format_state_prompt(state, valid_moves)
        
        try:
            response = requests.post(
                self.api_endpoint,
                json={'prompt': prompt, 'state': _state_to_dict(state)},
                timeout=self.timeout
            )
            response.raise_for_status()
            result = response.json()
            return parse_reasoner_response(result, valid_moves)
        except Exception as e:
            # Fallback to first valid move on error
            return valid_moves[0] if valid_moves else None


def format_state_prompt(state: PuzzleState, valid_moves: List[Move]) -> str:
    """Format current state and moves into prompt for reasoner."""
    prompt = f"""Current puzzle state:
    Left bank: {sorted(state.left_bank)}
    Right bank: {sorted(state.right_bank)}
    Boat position: {state.boat_position}
    
    Valid moves ({len(valid_moves)}):
    """
    
    for i, move in enumerate(valid_moves):
        items = sorted(move.items_moved) if move.items_moved else ['boat only']
        prompt += f"\n    {i}: Move {items} to {move.to_state.boat_position} bank"
    
    prompt += "\n\nSelect the best move index to reach the goal (all items on right bank)."
    return prompt


def parse_reasoner_response(response: Dict[str, Any], valid_moves: List[Move]) -> Optional[Move]:
    """Parse reasoner API response and return selected move."""
    try:
        move_index = response.get('move_index', 0)
        if 0 <= move_index < len(valid_moves):
            return valid_moves[move_index]
    except (KeyError, ValueError, TypeError):
        pass
    
    return valid_moves[0] if valid_moves else None


def _state_to_dict(state: PuzzleState) -> Dict[str, Any]:
    """Convert state to dictionary for JSON serialization."""
    return {
        'left_bank': sorted(state.left_bank),
        'right_bank': sorted(state.right_bank),
        'boat_position': state.boat_position
    }
