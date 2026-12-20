from dataclasses import dataclass
from typing import List

@dataclass
class Puzzle:
    grid: List[List[int]]
    id: int = None
    timestamp: str = None

@dataclass
class SolverState:
    grid: List[List[int]]
    candidates: List[List[set]] = None

@dataclass
class SolveResult:
    grid: List[List[int]]
    time: float
    status: str
