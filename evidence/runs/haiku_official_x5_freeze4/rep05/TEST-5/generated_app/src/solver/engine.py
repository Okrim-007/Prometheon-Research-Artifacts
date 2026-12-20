from src.solver.validator import is_valid_placement
from src.models import SolverState, SolveResult

class SudokuSolver:
    def __init__(self, grid):
        self.original_grid = [row[:] for row in grid]
        self.grid = [row[:] for row in grid]
        self.candidates = [[set(range(1, 10)) if grid[i][j] == 0 else set() for j in range(9)] for i in range(9)]
        self.steps = 0
        self._initialize_candidates()
    
    def _initialize_candidates(self):
        for i in range(9):
            for j in range(9):
                if self.grid[i][j] != 0:
                    self.candidates[i][j] = set()
                else:
                    self.candidates[i][j] = set(range(1, 10))
                    for num in range(1, 10):
                        if not is_valid_placement(self.grid, i, j, num):
                            self.candidates[i][j].discard(num)
    
    def apply_constraint_propagation(self):
        changed = True
        while changed:
            changed = False
            for i in range(9):
                for j in range(9):
                    if self.grid[i][j] == 0 and len(self.candidates[i][j]) == 1:
                        num = list(self.candidates[i][j])[0]
                        self.grid[i][j] = num
                        self.candidates[i][j] = set()
                        self._update_candidates(i, j, num)
                        changed = True
                        self.steps += 1
            for i in range(9):
                for num in range(1, 10):
                    positions = [j for j in range(9) if num in self.candidates[i][j]]
                    if len(positions) == 1:
                        j = positions[0]
                        if self.grid[i][j] == 0:
                            self.grid[i][j] = num
                            self.candidates[i][j] = set()
                            self._update_candidates(i, j, num)
                            changed = True
                            self.steps += 1
            for j in range(9):
                for num in range(1, 10):
                    positions = [i for i in range(9) if num in self.candidates[i][j]]
                    if len(positions) == 1:
                        i = positions[0]
                        if self.grid[i][j] == 0:
                            self.grid[i][j] = num
                            self.candidates[i][j] = set()
                            self._update_candidates(i, j, num)
                            changed = True
                            self.steps += 1
    
    def _update_candidates(self, row, col, num):
        for j in range(9):
            self.candidates[row][j].discard(num)
        for i in range(9):
            self.candidates[i][col].discard(num)
        box_row, box_col = 3 * (row // 3), 3 * (col // 3)
        for i in range(box_row, box_row + 3):
            for j in range(box_col, box_col + 3):
                self.candidates[i][j].discard(num)
    
    def solve(self):
        self.apply_constraint_propagation()
        for i in range(9):
            for j in range(9):
                if self.grid[i][j] == 0:
                    if len(self.candidates[i][j]) == 0:
                        return False
                    for num in list(self.candidates[i][j]):
                        self.grid[i][j] = num
                        old_candidates = [row[:] for row in self.candidates]
                        self.candidates[i][j] = set()
                        self._update_candidates(i, j, num)
                        self.steps += 1
                        if self.solve():
                            return True
                        self.grid[i][j] = 0
                        self.candidates = old_candidates
                        self.steps -= 1
                    return False
        return True

def solve(grid):
    solver = SudokuSolver(grid)
    if solver.solve():
        return SolveResult(True, solver.grid, solver.steps)
    return SolveResult(False, solver.grid, solver.steps, "No solution found")
