from dataclasses import dataclass, field
from typing import List

@dataclass
class Cell:
    row: int
    col: int
    value: int = 0
    candidates: set = field(default_factory=lambda: set(range(1, 10)))

@dataclass
class Puzzle:
    grid: List[List[int]]
    original_grid: List[List[int]]
    puzzle_id: int = None

@dataclass
class SolveSession:
    puzzle_id: int
    solution_grid: List[List[int]]
    steps: int
    duration_seconds: float
    session_id: int = None
