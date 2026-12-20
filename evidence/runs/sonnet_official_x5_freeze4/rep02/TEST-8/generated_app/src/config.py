import os
from pathlib import Path
from dataclasses import dataclass


@dataclass
class Config:
    """Application configuration."""
    reasoner_api_endpoint: str
    database_path: Path
    max_iterations: int
    request_timeout: int
    

DEFAULT_CONFIG = Config(
    reasoner_api_endpoint=os.getenv('REASONER_API_ENDPOINT', 'http://localhost:8000/reason'),
    database_path=Path(os.getenv('DATABASE_PATH', 'puzzle_solver.db')),
    max_iterations=int(os.getenv('MAX_ITERATIONS', '50')),
    request_timeout=int(os.getenv('REQUEST_TIMEOUT', '30'))
)


def load_config() -> Config:
    """Load configuration from environment variables with defaults."""
    return DEFAULT_CONFIG
