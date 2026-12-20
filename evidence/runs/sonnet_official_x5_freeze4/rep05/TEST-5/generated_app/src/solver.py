from typing import List, Optional, Tuple
import sys
sys.path.insert(0, 'src')
from validator import is_valid_placement

def find_empty_cell(grid: List[List[int]]) -> Optional[Tuple[int, int]]:
    """Find the next empty cell (containing 0) in the grid."""
    for i in range(9):
        for j in range(9):
            if grid[i][j] == 0:
                return (i, j)
    return None

def is_safe(grid: List[List[int]], row: int, col: int, num: int) -> bool:
    """Check if placing num at (row, col) is safe."""
    return is_valid_placement(grid, row, col, num)

def solve_sudoku(grid: List[List[int]]) -> bool:
    """Solve Sudoku puzzle using backtracking algorithm."""
    empty = find_empty_cell(grid)
    
    if empty is None:
        return True  # Puzzle solved
    
    row, col = empty
    
    for num in range(1, 10):
        if is_safe(grid, row, col, num):
            grid[row][col] = num
            
            if solve_sudoku(grid):
                return True
            
            grid[row][col] = 0  # Backtrack
    
    return False
