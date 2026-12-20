"""HTTP client for external LLM-based reasoning system."""
import json
import urllib.request
import urllib.error
from dataclasses import dataclass
from typing import Optional, List, Dict, Any


@dataclass
class ReasoningRequest:
    """Request to external reasoner."""
    puzzle_state: Dict[str, Any]
    puzzle_type: str
    context: Optional[str] = None

    def to_dict(self) -> dict:
        return {
            'puzzle_state': self.puzzle_state,
            'puzzle_type': self.puzzle_type,
            'context': self.context
        }


@dataclass
class ReasoningResponse:
    """Response from external reasoner."""
    success: bool
    moves: List[Dict[str, Any]]
    reasoning: str
    error: Optional[str] = None

    @staticmethod
    def from_dict(data: dict) -> 'ReasoningResponse':
        return ReasoningResponse(
            success=data.get('success', False),
            moves=data.get('moves', []),
            reasoning=data.get('reasoning', ''),
            error=data.get('error')
        )


def query_external_reasoner(
    endpoint: str,
    request: ReasoningRequest,
    timeout: int = 30
) -> ReasoningResponse:
    """Query external LLM-based reasoning system via HTTP.
    
    Args:
        endpoint: URL of the reasoning service
        request: ReasoningRequest object
        timeout: Request timeout in seconds
    
    Returns:
        ReasoningResponse object
    """
    try:
        # Prepare request
        data = json.dumps(request.to_dict()).encode('utf-8')
        req = urllib.request.Request(
            endpoint,
            data=data,
            headers={'Content-Type': 'application/json'}
        )
        
        # Make request
        with urllib.request.urlopen(req, timeout=timeout) as response:
            response_data = json.loads(response.read().decode('utf-8'))
            return ReasoningResponse.from_dict(response_data)
    
    except urllib.error.HTTPError as e:
        error_msg = f"HTTP {e.code}: {e.reason}"
        try:
            error_body = e.read().decode('utf-8')
            error_msg += f" - {error_body}"
        except:
            pass
        return ReasoningResponse(
            success=False,
            moves=[],
            reasoning='',
            error=error_msg
        )
    
    except urllib.error.URLError as e:
        return ReasoningResponse(
            success=False,
            moves=[],
            reasoning='',
            error=f"Connection error: {str(e.reason)}"
        )
    
    except json.JSONDecodeError as e:
        return ReasoningResponse(
            success=False,
            moves=[],
            reasoning='',
            error=f"Invalid JSON response: {str(e)}"
        )
    
    except Exception as e:
        return ReasoningResponse(
            success=False,
            moves=[],
            reasoning='',
            error=f"Unexpected error: {str(e)}"
        )
