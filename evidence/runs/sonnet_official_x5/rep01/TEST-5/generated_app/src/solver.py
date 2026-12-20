from validator import is_valid_placement

def solve_sudoku(grid):
    """Solve the Sudoku puzzle using backtracking. Returns True if solved, False otherwise."""
    empty = find_empty_cell(grid)
    if not empty:
        return True
    
    row, col = empty
    
    for num in range(1, 10):
        if is_valid_placement(grid, row, col, num):
            grid[row][col] = num
            
            if solve_sudoku(grid):
                return True
            
            grid[row][col] = 0
    
    return False

def find_empty_cell(grid):
    """Find the next empty cell (with value 0). Returns (row, col) or None."""
    for row in range(9):
        for col in range(9):
            if grid[row][col] == 0:
                return (row, col)
    return None
