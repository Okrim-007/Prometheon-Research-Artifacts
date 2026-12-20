from src.validator import is_valid_placement

def solve_sudoku(grid):
    """Solve Sudoku puzzle using backtracking. Modifies grid in-place. Returns True if solved."""
    empty = find_empty_cell(grid)
    if empty is None:
        return True  # Puzzle solved
    
    row, col = empty
    
    for num in range(1, 10):
        if is_valid_placement(grid, row, col, num):
            grid[row][col] = num
            
            if solve_sudoku(grid):
                return True
            
            grid[row][col] = 0  # Backtrack
    
    return False

def find_empty_cell(grid):
    """Find first empty cell (value 0) in grid. Returns (row, col) or None."""
    for i in range(9):
        for j in range(9):
            if grid[i][j] == 0:
                return (i, j)
    return None
