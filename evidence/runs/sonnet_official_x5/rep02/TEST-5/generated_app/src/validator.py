def validate_puzzle_input(grid):
    """Validate that puzzle input is a 9x9 grid with digits 0-9."""
    if not isinstance(grid, list) or len(grid) != 9:
        return False
    
    for row in grid:
        if not isinstance(row, list) or len(row) != 9:
            return False
        for cell in row:
            if not isinstance(cell, int) or cell < 0 or cell > 9:
                return False
    
    return True

def validate_solution_completeness(grid):
    """Check if grid is completely filled (no zeros)."""
    for row in grid:
        for cell in row:
            if cell == 0:
                return False
    return True

def is_valid_placement(grid, row, col, num):
    """Check if placing num at (row, col) violates Sudoku constraints."""
    # Check row
    for c in range(9):
        if grid[row][c] == num:
            return False
    
    # Check column
    for r in range(9):
        if grid[r][col] == num:
            return False
    
    # Check 3x3 box
    box_row = (row // 3) * 3
    box_col = (col // 3) * 3
    for r in range(box_row, box_row + 3):
        for c in range(box_col, box_col + 3):
            if grid[r][c] == num:
                return False
    
    return True
