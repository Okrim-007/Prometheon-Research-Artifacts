from typing import Optional
from src.sudoku_grid import SudokuGrid

class SolutionOutput:
    def __init__(self, solved_grid: Optional[SudokuGrid], solved: bool, message: str = ""):
        self.solved_grid = solved_grid
        self.solved = solved
        self.message = message

    def __str__(self) -> str:
        if self.solved and self.solved_grid is not None:
            return f"Solved Sudoku:\n{self.solved_grid}"
        else:
            return f"No solution found. {self.message}"