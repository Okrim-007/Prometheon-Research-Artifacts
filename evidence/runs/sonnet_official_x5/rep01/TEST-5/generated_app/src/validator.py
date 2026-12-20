def validate_grid(grid):
    """Check if the current grid state is valid (no constraint violations)."""
    for row in range(9):
        for col in range(9):
            if grid[row][col] != 0:
                num = grid[row][col]
                grid[row][col] = 0
                if not is_valid_placement(grid, row, col, num):
                    grid[row][col] = num
                    return False
                grid[row][col] = num
    return True

def is_valid_placement(grid, row, col, num):
    """Check if placing num at (row, col) violates Sudoku constraints."""
    for c in range(9):
        if grid[row][c] == num:
            return False
    
    for r in range(9):
        if grid[r][col] == num:
            return False
    
    box_row = (row // 3) * 3
    box_col = (col // 3) * 3
    for r in range(box_row, box_row + 3):
        for c in range(box_col, box_col + 3):
            if grid[r][c] == num:
                return False
    
    return True

def is_complete(grid):
    """Check if the grid is completely filled (no zeros)."""
    for row in range(9):
        for col in range(9):
            if grid[row][col] == 0:
                return False
    return True
