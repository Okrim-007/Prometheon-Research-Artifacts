from typing import List

class SolverResult:
    def __init__(self, solved: bool, steps: List[str], solution: List[List[int]]):
        self.solved = solved
        self.steps = steps
        self.solution = solution

    def __str__(self) -> str:
        status = "Solved" if self.solved else "Unsolved"
        return f"SolverResult: {status}, Steps: {len(self.steps)}"
