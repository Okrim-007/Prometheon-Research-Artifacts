import os
import json
from dataclasses import dataclass
from pathlib import Path

@dataclass
class Config:
    reasoning_system_url: str
    max_iterations: int
    database_path: str

def load_config() -> Config:
    url = os.environ.get('REASONING_SYSTEM_URL')
    
    if url is None:
        config_path = Path('config.json')
        if config_path.exists():
            with open(config_path, 'r') as f:
                config_data = json.load(f)
                url = config_data.get('reasoning_system_url', 'http://localhost:8000/reason')
        else:
            url = 'http://localhost:8000/reason'
    
    max_iterations = int(os.environ.get('MAX_ITERATIONS', '50'))
    database_path = os.environ.get('DATABASE_PATH', 'puzzle_solutions.db')
    
    return Config(
        reasoning_system_url=url,
        max_iterations=max_iterations,
        database_path=database_path
    )
