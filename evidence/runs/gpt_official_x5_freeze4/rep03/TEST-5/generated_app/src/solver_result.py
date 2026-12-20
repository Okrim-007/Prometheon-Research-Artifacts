from typing import List, Optional

class SolverResult:
    def __init__(self, solved_grid: List[List[Optional[int]]], solved: bool, steps: List[str]):
        self.solved_grid = [list(row) for row in solved_grid]
        self.solved = solved
        self.steps = list(steps)
