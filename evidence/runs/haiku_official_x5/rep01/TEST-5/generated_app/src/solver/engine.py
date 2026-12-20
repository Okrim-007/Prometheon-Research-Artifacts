from src.solver.validator import is_safe
from src.utils.timer import Timer

class SudokuSolver:
    def __init__(self):
        self.timer = Timer()
    
    def solve(self, grid):
        self.timer.start()
        grid_copy = [row[:] for row in grid]
        
        if self.backtrack(grid_copy):
            elapsed = self.timer.elapsed_time()
            return {
                'grid': grid_copy,
                'time': elapsed,
                'status': 'solved'
            }
        return None
    
    def backtrack(self, grid):
        for i in range(9):
            for j in range(9):
                if grid[i][j] == 0:
                    for num in range(1, 10):
                        if is_safe(grid, i, j, num):
                            grid[i][j] = num
                            if self.backtrack(grid):
                                return True
                            grid[i][j] = 0
                    return False
        return True
    
    def apply_constraints(self, grid):
        pass
