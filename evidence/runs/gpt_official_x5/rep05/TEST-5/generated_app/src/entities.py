from typing import List, Optional

class SudokuPuzzle:
    def __init__(self, grid: List[List[Optional[int]]]):
        if len(grid) != 9 or any(len(row) != 9 for row in grid):
            raise ValueError("Grid must be 9x9")
        for row in grid:
            for cell in row:
                if cell is not None and (cell < 1 or cell > 9):
                    raise ValueError("Cell values must be None or integers 1-9")
        self.grid = grid

    def is_complete(self) -> bool:
        return all(all(cell is not None for cell in row) for row in self.grid)

    def copy(self) -> 'SudokuPuzzle':
        new_grid = [row[:] for row in self.grid]
        return SudokuPuzzle(new_grid)

class SolverResult:
    def __init__(self, solved: bool, puzzle: Optional[SudokuPuzzle], message: str):
        self.solved = solved
        self.puzzle = puzzle
        self.message = message
