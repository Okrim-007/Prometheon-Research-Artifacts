from copy import deepcopy
from src.utils import is_valid_move

class SudokuSolver:
    def __init__(self, grid):
        self.grid = deepcopy(grid)
        self.original_grid = deepcopy(grid)
        self.steps = 0

    def solve(self):
        self.steps = 0
        if self._backtrack():
            return self.grid, self.steps
        return None, self.steps

    def _backtrack(self):
        for row in range(9):
            for col in range(9):
                if self.grid[row][col] == 0:
                    for num in range(1, 10):
                        if is_valid_move(self.grid, row, col, num):
                            self.grid[row][col] = num
                            self.steps += 1
                            if self._backtrack():
                                return True
                            self.grid[row][col] = 0
                    return False
        return True

def validate_puzzle(grid):
    if not grid or len(grid) != 9:
        return False
    for row in grid:
        if len(row) != 9:
            return False
        for val in row:
            if not isinstance(val, int) or val < 0 or val > 9:
                return False
    return True

def solve(grid):
    if not validate_puzzle(grid):
        return None, 0
    solver = SudokuSolver(grid)
    return solver.solve()
