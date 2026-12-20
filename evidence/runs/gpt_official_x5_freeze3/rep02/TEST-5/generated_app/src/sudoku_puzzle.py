from typing import List, Optional

class SudokuPuzzle:
    def __init__(self, grid: Optional[List[List[int]]] = None, difficulty: Optional[str] = None):
        if grid is None:
            # Initialize empty 9x9 grid
            self.grid = [[0 for _ in range(9)] for _ in range(9)]
        else:
            if len(grid) != 9 or any(len(row) != 9 for row in grid):
                raise ValueError("Grid must be a 9x9 list of lists")
            self.grid = [row[:] for row in grid]
        self.difficulty = difficulty

    def get_cell(self, row: int, col: int) -> int:
        return self.grid[row][col]

    def set_cell(self, row: int, col: int, value: int) -> None:
        if not (0 <= value <= 9):
            raise ValueError("Cell value must be between 0 and 9")
        self.grid[row][col] = value

    def is_solved(self) -> bool:
        for row in range(9):
            for col in range(9):
                if self.grid[row][col] == 0:
                    return False
        return True

    def copy(self) -> 'SudokuPuzzle':
        return SudokuPuzzle([row[:] for row in self.grid], self.difficulty)
