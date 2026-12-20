"""Interface to external LLM-based reasoning system via HTTP."""
import json
import urllib.request
import urllib.error
from typing import Dict, Any, Optional
from src.puzzle_state import PuzzleState, Move
from src.config import REASONER_API_URL


def format_state_prompt(state: PuzzleState, valid_moves: list) -> str:
    """Format puzzle state into prompt for reasoner."""
    prompt = f"Current puzzle state (move {state.move_count}):\n"
    prompt += str(state) + "\n\n"
    prompt += f"Valid moves ({len(valid_moves)}): \n"
    for i, move in enumerate(valid_moves, 1):
        prompt += f"{i}. {move}\n"
    prompt += "\nSelect the best move by number (1-" + str(len(valid_moves)) + ")."
    return prompt


def parse_reasoner_response(response_text: str, valid_moves: list) -> Optional[Move]:
    """Parse reasoner response and extract selected move."""
    try:
        data = json.loads(response_text)
        if "move_index" in data:
            idx = int(data["move_index"]) - 1
            if 0 <= idx < len(valid_moves):
                return valid_moves[idx]
        elif "reasoning" in data:
            # Try to extract number from reasoning text
            text = data["reasoning"]
            for word in text.split():
                if word.isdigit():
                    idx = int(word) - 1
                    if 0 <= idx < len(valid_moves):
                        return valid_moves[idx]
    except (json.JSONDecodeError, ValueError, KeyError):
        pass
    
    # Fallback: return first valid move
    return valid_moves[0] if valid_moves else None


def query_reasoner(state: PuzzleState, valid_moves: list) -> Dict[str, Any]:
    """Query external reasoner and return response."""
    prompt = format_state_prompt(state, valid_moves)
    
    request_data = {
        "prompt": prompt,
        "state": str(state),
        "move_count": state.move_count
    }
    
    try:
        req = urllib.request.Request(
            REASONER_API_URL,
            data=json.dumps(request_data).encode('utf-8'),
            headers={'Content-Type': 'application/json'}
        )
        
        with urllib.request.urlopen(req, timeout=30) as response:
            response_text = response.read().decode('utf-8')
            selected_move = parse_reasoner_response(response_text, valid_moves)
            
            return {
                "success": True,
                "response": response_text,
                "selected_move": selected_move,
                "reasoning": response_text
            }
    
    except urllib.error.URLError as e:
        # Fallback to simple heuristic if reasoner unavailable
        return {
            "success": False,
            "error": str(e),
            "selected_move": valid_moves[0] if valid_moves else None,
            "reasoning": "Reasoner unavailable, using fallback heuristic"
        }
    except Exception as e:
        return {
            "success": False,
            "error": str(e),
            "selected_move": None,
            "reasoning": f"Error: {e}"
        }
