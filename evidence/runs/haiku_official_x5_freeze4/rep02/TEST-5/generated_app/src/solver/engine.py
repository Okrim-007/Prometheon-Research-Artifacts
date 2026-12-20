from src.solver.validator import is_safe
from src.solver.state import SolverState, initialize_state, update_candidates

class SudokuSolver:
    def __init__(self, grid):
        self.grid = [row[:] for row in grid]
        self.state = initialize_state(self.grid)
    
    def solve(self):
        if self.backtrack():
            return self.grid
        return None
    
    def backtrack(self):
        for i in range(9):
            for j in range(9):
                if self.grid[i][j] == 0:
                    for num in range(1, 10):
                        if is_safe(self.grid, i, j, num):
                            self.grid[i][j] = num
                            self.state.candidates[i][j] = set()
                            if self.backtrack():
                                return True
                            self.grid[i][j] = 0
                            update_candidates(self.state, self.grid, i, j)
                    return False
        return True
    
    def apply_constraints(self):
        changed = True
        while changed:
            changed = False
            for i in range(9):
                for j in range(9):
                    if self.grid[i][j] == 0 and len(self.state.candidates[i][j]) == 1:
                        num = list(self.state.candidates[i][j])[0]
                        self.grid[i][j] = num
                        self.state.candidates[i][j] = set()
                        changed = True
