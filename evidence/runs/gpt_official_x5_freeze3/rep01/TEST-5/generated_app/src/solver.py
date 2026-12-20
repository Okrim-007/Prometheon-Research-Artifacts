from typing import Optional
from src.sudoku_grid import SudokuGrid

class Solver:
    def __init__(self, grid: SudokuGrid):
        self.grid = grid.copy()

    def solve(self) -> Optional[SudokuGrid]:
        if not self.grid.is_valid_grid():
            return None
        if self._solve_recursive():
            return self.grid
        return None

    def _solve_recursive(self) -> bool:
        for r in range(self.grid.SIZE):
            for c in range(self.grid.SIZE):
                if self.grid.grid[r][c] == 0:
                    for val in range(1, 10):
                        if self.grid.is_valid_value(r, c, val):
                            self.grid.grid[r][c] = val
                            if self._solve_recursive():
                                return True
                            self.grid.grid[r][c] = 0
                    return False
        return True

    def validate_solution(self) -> bool:
        # Check if the grid is fully filled and valid
        for r in range(self.grid.SIZE):
            for c in range(self.grid.SIZE):
                val = self.grid.grid[r][c]
                if val == 0 or not self.grid.is_valid_value(r, c, val):
                    return False
        return True
