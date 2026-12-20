from dataclasses import dataclass
from typing import Optional


@dataclass
class ApiConfiguration:
    """Domain model for API configuration."""
    id: Optional[int]
    api_url: str
    api_key: Optional[str]
    timeout_seconds: int
    
    def __post_init__(self):
        if self.timeout_seconds <= 0:
            raise ValueError("Timeout must be positive")
