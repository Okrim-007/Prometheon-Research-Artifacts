"""Interfaces with external LLM-based reasoning system for move selection."""

import json
from typing import List, Tuple, Optional
from dataclasses import dataclass
from urllib.request import Request, urlopen
from urllib.error import URLError, HTTPError
from src.puzzle_state import PuzzleState, Move, Entity
from src.config import REASONING_ENDPOINT, TIMEOUT_SECONDS


@dataclass
class ReasoningRequest:
    """Request structure for reasoning system."""
    current_state: PuzzleState
    valid_moves: List[Tuple[Move, PuzzleState]]
    visited_states: set[PuzzleState]
    move_history: List[Move]


@dataclass
class ReasoningResponse:
    """Response structure from reasoning system."""
    selected_move_index: int
    reasoning: str
    success: bool
    error_message: Optional[str] = None


class ReasoningClient:
    """Client for interacting with external reasoning system."""
    
    def __init__(self, endpoint: str = REASONING_ENDPOINT, timeout: int = TIMEOUT_SECONDS):
        self.endpoint = endpoint
        self.timeout = timeout
    
    def _format_state_for_llm(self, state: PuzzleState) -> dict:
        """Formats a puzzle state for LLM consumption."""
        return {
            "left_bank": sorted([e.value for e in state.left_bank]),
            "right_bank": sorted([e.value for e in state.right_bank]),
            "farmer_position": state.farmer_position.value
        }
    
    def _format_move_for_llm(self, move: Move) -> str:
        """Formats a move for LLM consumption."""
        return str(move)
    
    def query_reasoning_system(self, request: ReasoningRequest) -> ReasoningResponse:
        """Queries the external reasoning system for move selection."""
        try:
            # Format request payload
            payload = {
                "current_state": self._format_state_for_llm(request.current_state),
                "valid_moves": [
                    {
                        "index": i,
                        "move": self._format_move_for_llm(move),
                        "resulting_state": self._format_state_for_llm(state)
                    }
                    for i, (move, state) in enumerate(request.valid_moves)
                ],
                "num_visited_states": len(request.visited_states),
                "move_history": [self._format_move_for_llm(m) for m in request.move_history]
            }
            
            # Make HTTP request
            req = Request(
                self.endpoint,
                data=json.dumps(payload).encode('utf-8'),
                headers={'Content-Type': 'application/json'}
            )
            
            with urlopen(req, timeout=self.timeout) as response:
                response_data = json.loads(response.read().decode('utf-8'))
            
            # Parse response
            selected_index = response_data.get("selected_move_index", 0)
            reasoning = response_data.get("reasoning", "No reasoning provided")
            
            # Validate index
            if not (0 <= selected_index < len(request.valid_moves)):
                return ReasoningResponse(
                    selected_move_index=0,
                    reasoning="Invalid index returned, using first move",
                    success=False,
                    error_message="Invalid move index from reasoning system"
                )
            
            return ReasoningResponse(
                selected_move_index=selected_index,
                reasoning=reasoning,
                success=True
            )
            
        except (URLError, HTTPError, TimeoutError) as e:
            # Network or HTTP errors - fall back to heuristic
            return ReasoningResponse(
                selected_move_index=self._heuristic_fallback(request),
                reasoning=f"Reasoning system unavailable, using heuristic: {str(e)}",
                success=False,
                error_message=str(e)
            )
        except (json.JSONDecodeError, KeyError, ValueError) as e:
            # Response parsing errors - fall back to heuristic
            return ReasoningResponse(
                selected_move_index=self._heuristic_fallback(request),
                reasoning=f"Invalid response format, using heuristic: {str(e)}",
                success=False,
                error_message=str(e)
            )
    
    def _heuristic_fallback(self, request: ReasoningRequest) -> int:
        """Simple heuristic for move selection when reasoning system fails."""
        # Prefer moves that haven't been visited
        for i, (move, state) in enumerate(request.valid_moves):
            if state not in request.visited_states:
                return i
        # If all visited, return first move
        return 0
