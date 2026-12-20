from src.validator import is_valid_placement

def solve_sudoku(grid):
    """Solve Sudoku puzzle using backtracking. Modifies grid in-place. Returns True if solved."""
    empty = find_empty_cell(grid)
    if not empty:
        return True  # No empty cells, puzzle solved
    
    row, col = empty
    
    for num in range(1, 10):
        if is_valid_placement(grid, row, col, num):
            grid[row][col] = num
            
            if solve_sudoku(grid):
                return True
            
            grid[row][col] = 0  # Backtrack
    
    return False

def find_empty_cell(grid):
    """Find the first empty cell (value 0) in the grid."""
    for r in range(9):
        for c in range(9):
            if grid[r][c] == 0:
                return (r, c)
    return None
