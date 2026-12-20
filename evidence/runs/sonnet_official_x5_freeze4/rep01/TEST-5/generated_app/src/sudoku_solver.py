from src.sudoku_grid import SudokuGrid
from src.sudoku_validator import SudokuValidator

class SudokuSolver:
    def __init__(self, grid):
        self.grid = grid
    
    def solve(self):
        return self._backtrack()
    
    def _backtrack(self):
        empty_cell = self.grid.find_empty_cell()
        
        if empty_cell is None:
            return True
        
        row, col = empty_cell
        
        for value in range(1, 10):
            if SudokuValidator.is_valid_placement(self.grid, row, col, value):
                self.grid.set_cell(row, col, value)
                
                if self._backtrack():
                    return True
                
                self.grid.set_cell(row, col, 0)
        
        return False
    
    @staticmethod
    def solve_puzzle(grid):
        solver = SudokuSolver(grid)
        if solver.solve():
            return grid
        return None