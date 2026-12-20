import json
import urllib.request
import urllib.error
from dataclasses import dataclass
from typing import Optional, List
from src.puzzle_state import PuzzleState, Move

@dataclass
class ReasoningRequest:
    current_state: dict
    valid_moves: List[dict]
    goal_state: dict
    
    def to_json(self) -> str:
        return json.dumps({
            'current_state': self.current_state,
            'valid_moves': self.valid_moves,
            'goal_state': self.goal_state
        })

@dataclass
class ReasoningResponse:
    recommended_move: Optional[dict]
    reasoning: str
    confidence: float

def query_reasoning_system(url: str, state: PuzzleState, valid_moves: List[Move]) -> ReasoningResponse:
    goal_state = {
        'left_bank': [],
        'right_bank': ['farmer', 'wolf', 'goat', 'cabbage'],
        'boat_position': 'right'
    }
    
    request_obj = ReasoningRequest(
        current_state=state.to_dict(),
        valid_moves=[m.to_dict() for m in valid_moves],
        goal_state=goal_state
    )
    
    try:
        req = urllib.request.Request(
            url,
            data=request_obj.to_json().encode('utf-8'),
            headers={'Content-Type': 'application/json'}
        )
        
        with urllib.request.urlopen(req, timeout=30) as response:
            response_data = json.loads(response.read().decode('utf-8'))
            
            return ReasoningResponse(
                recommended_move=response_data.get('recommended_move'),
                reasoning=response_data.get('reasoning', ''),
                confidence=response_data.get('confidence', 0.0)
            )
    
    except urllib.error.URLError as e:
        return ReasoningResponse(
            recommended_move=None,
            reasoning=f'Error contacting reasoning system: {str(e)}',
            confidence=0.0
        )
    except json.JSONDecodeError as e:
        return ReasoningResponse(
            recommended_move=None,
            reasoning=f'Invalid JSON response: {str(e)}',
            confidence=0.0
        )
    except Exception as e:
        return ReasoningResponse(
            recommended_move=None,
            reasoning=f'Unexpected error: {str(e)}',
            confidence=0.0
        )
