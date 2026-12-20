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
    move_history: List[dict]

    def to_json(self) -> str:
        return json.dumps({
            "current_state": self.current_state,
            "valid_moves": self.valid_moves,
            "move_history": self.move_history
        })

@dataclass
class ReasoningResponse:
    recommended_move: Optional[Move]
    reasoning: str
    confidence: float

def query_reasoning_system(url: str, state: PuzzleState, valid_moves: List[Move], move_history: List[Move]) -> ReasoningResponse:
    request_data = ReasoningRequest(
        current_state=state.to_dict(),
        valid_moves=[{"passenger": m.passenger, "direction": m.direction} for m in valid_moves],
        move_history=[{"passenger": m.passenger, "direction": m.direction} for m in move_history]
    )

    try:
        req = urllib.request.Request(
            url,
            data=request_data.to_json().encode('utf-8'),
            headers={'Content-Type': 'application/json'}
        )
        
        with urllib.request.urlopen(req, timeout=30) as response:
            response_data = json.loads(response.read().decode('utf-8'))
            
            recommended_move = None
            if response_data.get("recommended_move"):
                move_data = response_data["recommended_move"]
                recommended_move = Move(
                    passenger=move_data.get("passenger"),
                    direction=move_data["direction"]
                )
            
            return ReasoningResponse(
                recommended_move=recommended_move,
                reasoning=response_data.get("reasoning", ""),
                confidence=response_data.get("confidence", 0.0)
            )
    
    except (urllib.error.URLError, urllib.error.HTTPError, json.JSONDecodeError, KeyError) as e:
        return ReasoningResponse(
            recommended_move=valid_moves[0] if valid_moves else None,
            reasoning=f"Fallback: reasoning system unavailable ({str(e)})",
            confidence=0.1
        )