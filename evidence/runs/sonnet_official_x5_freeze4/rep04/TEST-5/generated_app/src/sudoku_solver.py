"""Core Sudoku solving logic including grid representation, constraint validation, backtracking algorithm, and constraint propagation."""

from typing import List, Tuple, Optional, Set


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
    
    def is_empty(self, row: int, col: int) -> bool:
        return self.grid[row][col] == 0
    
    def copy(self) -> 'SudokuGrid':
        return SudokuGrid(self.grid)
    
    def to_list(self) -> List[List[int]]:
        return [row[:] for row in self.grid]


class SudokuSolver:
    """Solves Sudoku puzzles using backtracking with constraint propagation."""
    
    def __init__(self, grid: SudokuGrid):
        self.grid = grid
    
    def is_valid(self, row: int, col: int, num: int) -> bool:
        """Check if placing num at (row, col) is valid."""
        # Check row
        for c in range(9):
            if c != col and self.grid.get(row, c) == num:
                return False
        
        # Check column
        for r in range(9):
            if r != row and self.grid.get(r, col) == num:
                return False
        
        # Check 3x3 box
        box_row, box_col = 3 * (row // 3), 3 * (col // 3)
        for r in range(box_row, box_row + 3):
            for c in range(box_col, box_col + 3):
                if (r, c) != (row, col) and self.grid.get(r, c) == num:
                    return False
        
        return True
    
    def get_candidates(self, row: int, col: int) -> Set[int]:
        """Get all valid candidates for a cell."""
        if not self.grid.is_empty(row, col):
            return set()
        
        candidates = set(range(1, 10))
        
        # Remove numbers in row
        for c in range(9):
            val = self.grid.get(row, c)
            if val != 0:
                candidates.discard(val)
        
        # Remove numbers in column
        for r in range(9):
            val = self.grid.get(r, col)
            if val != 0:
                candidates.discard(val)
        
        # Remove numbers in 3x3 box
        box_row, box_col = 3 * (row // 3), 3 * (col // 3)
        for r in range(box_row, box_row + 3):
            for c in range(box_col, box_col + 3):
                val = self.grid.get(r, c)
                if val != 0:
                    candidates.discard(val)
        
        return candidates
    
    def find_empty_cell(self) -> Optional[Tuple[int, int]]:
        """Find the next empty cell, preferring cells with fewer candidates."""
        min_candidates = 10
        best_cell = None
        
        for row in range(9):
            for col in range(9):
                if self.grid.is_empty(row, col):
                    candidates = self.get_candidates(row, col)
                    if len(candidates) == 0:
                        return (row, col)  # Dead end
                    if len(candidates) < min_candidates:
                        min_candidates = len(candidates)
                        best_cell = (row, col)
        
        return best_cell
    
    def solve(self) -> bool:
        """Solve the Sudoku puzzle using backtracking."""
        cell = self.find_empty_cell()
        
        if cell is None:
            return True  # Puzzle solved
        
        row, col = cell
        candidates = self.get_candidates(row, col)
        
        if not candidates:
            return False  # No valid candidates
        
        for num in candidates:
            self.grid.set(row, col, num)
            
            if self.solve():
                return True
            
            self.grid.set(row, col, 0)  # Backtrack
        
        return False


def validate_grid(grid: List[List[int]]) -> bool:
    """Validate that a grid is a valid Sudoku puzzle (not necessarily solvable)."""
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
                # Temporarily remove the value and check if it's valid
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
        return sudoku_grid.to_list()
    else:
        return None
