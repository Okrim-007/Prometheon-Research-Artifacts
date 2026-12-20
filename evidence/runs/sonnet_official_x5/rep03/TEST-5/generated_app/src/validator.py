def validate_puzzle_input(grid):
    """Validate that puzzle input is a 9x9 grid with digits 0-9."""
    if len(grid) != 9:
        return False
    
    for row in grid:
        if len(row) != 9:
            return False
        for cell in row:
            if not isinstance(cell, int) or cell < 0 or cell > 9:
                return False
    
    # Check initial constraints
    for i in range(9):
        for j in range(9):
            if grid[i][j] != 0:
                val = grid[i][j]
                grid[i][j] = 0
                if not is_valid_placement(grid, i, j, val):
                    grid[i][j] = val
                    return False
                grid[i][j] = val
    
    return True

def validate_solution_completeness(grid):
    """Validate that a solution is complete (no zeros) and satisfies all constraints."""
    for row in grid:
        for cell in row:
            if cell == 0:
                return False
    
    for i in range(9):
        for j in range(9):
            val = grid[i][j]
            grid[i][j] = 0
            if not is_valid_placement(grid, i, j, val):
                grid[i][j] = val
                return False
            grid[i][j] = val
    
    return True

def is_valid_placement(grid, row, col, num):
    """Check if placing num at (row, col) violates Sudoku constraints."""
    # Check row
    for j in range(9):
        if grid[row][j] == num:
            return False
    
    # Check column
    for i in range(9):
        if grid[i][col] == num:
            return False
    
    # Check 3x3 box
    box_row = (row // 3) * 3
    box_col = (col // 3) * 3
    for i in range(box_row, box_row + 3):
        for j in range(box_col, box_col + 3):
            if grid[i][j] == num:
                return False
    
    return True
