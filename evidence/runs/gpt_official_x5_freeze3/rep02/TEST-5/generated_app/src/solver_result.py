from typing import List

class SolverResult:
    def __init__(self, solved_grid: List[List[int]], steps: List[str], success: bool):
        self.solved_grid = [row[:] for row in solved_grid]
        self.steps = steps[:]  # List of strings describing solving steps
        self.success = success
