from dataclasses import dataclass
from typing import List

@dataclass
class Puzzle:
    grid: List[List[int]]
    difficulty: str = "unknown"
    timestamp: str = ""
    puzzle_id: int = -1

@dataclass
class SolverState:
    grid: List[List[int]]
    candidates: List[List[set]]
    steps: int = 0

@dataclass
class SolveResult:
    solved: bool
    grid: List[List[int]]
    steps: int
    error: str = ""
