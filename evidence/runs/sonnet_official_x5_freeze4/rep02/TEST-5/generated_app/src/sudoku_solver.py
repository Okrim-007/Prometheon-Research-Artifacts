"""Core Sudoku solving logic including grid representation, constraint validation, backtracking algorithm, and solution verification."""

from typing import List, Tuple, Optional


class SudokuGrid:
    """Represents a 9x9 Sudoku grid."""
    
    def __init__(self, grid: List[List[int]]):
        if len(grid) != 9 or any(len(row) != 9 for row in grid):
            raise ValueError("Grid must be 9x9")
        self.grid = [row[:] for row in grid]
    
    def get(self, row: int, col: int) -> int:
        return self.grid[row][col]
    
    def set(self, row: int, col: int, value: int) -> None:
        self.grid[row][col] = value
    
    def copy(self) -> 'SudokuGrid':
        return SudokuGrid(self.grid)
    
    def to_list(self) -> List[List[int]]:
        return [row[:] for row in self.grid]


class SudokuSolver:
    """Solves Sudoku puzzles using backtracking algorithm."""
    
    def __init__(self, grid: SudokuGrid):
        self.grid = grid.copy()
    
    def is_valid(self, row: int, col: int, num: int) -> bool:
        """Check if placing num at (row, col) is valid."""
        # Check row
        for c in range(9):
            if self.grid.get(row, c) == num:
                return False
        
        # Check column
        for r in range(9):
            if self.grid.get(r, col) == num:
                return False
        
        # Check 3x3 box
        box_row, box_col = 3 * (row // 3), 3 * (col // 3)
        for r in range(box_row, box_row + 3):
            for c in range(box_col, box_col + 3):
                if self.grid.get(r, c) == num:
                    return False
        
        return True
    
    def find_empty(self) -> Optional[Tuple[int, int]]:
        """Find the next empty cell (with value 0)."""
        for row in range(9):
            for col in range(9):
                if self.grid.get(row, col) == 0:
                    return (row, col)
        return None
    
    def solve(self) -> bool:
        """Solve the Sudoku puzzle using backtracking."""
        empty = self.find_empty()
        if empty is None:
            return True
        
        row, col = empty
        for num in range(1, 10):
            if self.is_valid(row, col, num):
                self.grid.set(row, col, num)
                if self.solve():
                    return True
                self.grid.set(row, col, 0)
        
        return False
    
    def get_solution(self) -> SudokuGrid:
        """Return the solved grid."""
        return self.grid.copy()


def validate_grid(grid: List[List[int]]) -> bool:
    """Validate that the input grid is a valid Sudoku puzzle."""
    if len(grid) != 9:
        return False
    
    for row in grid:
        if len(row) != 9:
            return False
        for val in row:
            if not isinstance(val, int) or val < 0 or val > 9:
                return False
    
    # Check for duplicates in rows, columns, and boxes
    sudoku_grid = SudokuGrid(grid)
    for row in range(9):
        for col in range(9):
            val = sudoku_grid.get(row, col)
            if val != 0:
                sudoku_grid.set(row, col, 0)
                solver = SudokuSolver(sudoku_grid)
                if not solver.is_valid(row, col, val):
                    return False
                sudoku_grid.set(row, col, val)
    
    return True


def solve_puzzle(grid: List[List[int]]) -> Optional[List[List[int]]]:
    """Solve a Sudoku puzzle and return the solution, or None if unsolvable."""
    if not validate_grid(grid):
        return None
    
    sudoku_grid = SudokuGrid(grid)
    solver = SudokuSolver(sudoku_grid)
    
    if solver.solve():
        return solver.get_solution().to_list()
    else:
        return None
