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
    config_path = Path("config.json")
    
    if config_path.exists():
        with open(config_path, "r") as f:
            data = json.load(f)
            return Config(
                reasoning_system_url=data.get("reasoning_system_url", os.getenv("REASONING_URL", "http://localhost:8000/reason")),
                max_iterations=data.get("max_iterations", 50),
                database_path=data.get("database_path", "puzzle_solutions.db")
            )
    
    return Config(
        reasoning_system_url=os.getenv("REASONING_URL", "http://localhost:8000/reason"),
        max_iterations=50,
        database_path="puzzle_solutions.db"
    )