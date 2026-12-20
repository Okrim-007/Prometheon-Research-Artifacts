"""HTTP client for external LLM-based reasoning system."""
import json
import urllib.request
import urllib.error
from dataclasses import dataclass
from typing import Optional, Dict, Any
from src.config import REASONER_ENDPOINT


@dataclass
class ReasoningRequest:
    """Request to external reasoning system."""
    puzzle_state: Dict[str, Any]
    query_type: str
    context: Optional[Dict[str, Any]] = None
    
    def to_dict(self):
        return {
            'puzzle_state': self.puzzle_state,
            'query_type': self.query_type,
            'context': self.context or {}
        }


@dataclass
class ReasoningResponse:
    """Response from external reasoning system."""
    success: bool
    solution: Optional[list]
    reasoning: str
    metadata: Dict[str, Any]
    
    @classmethod
    def from_dict(cls, data):
        return cls(
            success=data.get('success', False),
            solution=data.get('solution'),
            reasoning=data.get('reasoning', ''),
            metadata=data.get('metadata', {})
        )


def query_external_reasoner(request: ReasoningRequest, timeout: int = 60) -> ReasoningResponse:
    """Query external LLM-based reasoning system via HTTP."""
    try:
        payload = json.dumps(request.to_dict()).encode('utf-8')
        
        req = urllib.request.Request(
            REASONER_ENDPOINT,
            data=payload,
            headers={'Content-Type': 'application/json'},
            method='POST'
        )
        
        with urllib.request.urlopen(req, timeout=timeout) as response:
            response_data = json.loads(response.read().decode('utf-8'))
            return ReasoningResponse.from_dict(response_data)
    
    except urllib.error.HTTPError as e:
        error_body = e.read().decode('utf-8') if e.fp else 'No error details'
        return ReasoningResponse(
            success=False,
            solution=None,
            reasoning=f"HTTP error {e.code}: {error_body}",
            metadata={'error_code': e.code}
        )
    
    except urllib.error.URLError as e:
        return ReasoningResponse(
            success=False,
            solution=None,
            reasoning=f"Connection error: {str(e.reason)}",
            metadata={'error_type': 'connection'}
        )
    
    except json.JSONDecodeError as e:
        return ReasoningResponse(
            success=False,
            solution=None,
            reasoning=f"Invalid JSON response: {str(e)}",
            metadata={'error_type': 'json_decode'}
        )
    
    except Exception as e:
        return ReasoningResponse(
            success=False,
            solution=None,
            reasoning=f"Unexpected error: {str(e)}",
            metadata={'error_type': 'unknown'}
        )
