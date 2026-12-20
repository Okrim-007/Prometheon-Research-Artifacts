"""Configuration management for reasoner endpoint and database path."""
import os
from dataclasses import dataclass
from typing import Optional


@dataclass
class Config:
    """Application configuration."""
    reasoner_endpoint: str
    database_path: str
    timeout_seconds: int = 30


def get_config() -> Config:
    """Get application configuration from environment or defaults."""
    reasoner_endpoint = os.environ.get(
        'REASONER_ENDPOINT',
        'http://localhost:8000/reason'
    )
    database_path = os.environ.get(
        'DATABASE_PATH',
        'puzzle_solver.db'
    )
    timeout_seconds = int(os.environ.get('TIMEOUT_SECONDS', '30'))
    
    return Config(
        reasoner_endpoint=reasoner_endpoint,
        database_path=database_path,
        timeout_seconds=timeout_seconds
    )
