def validate_puzzle_input(grid):
    """Validate that puzzle input is well-formed and follows Sudoku constraints."""
    if len(grid) != 9:
        return False, "Grid must have exactly 9 rows"
    
    for i, row in enumerate(grid):
        if len(row) != 9:
            return False, f"Row {i} must have exactly 9 columns"
        
        for j, cell in enumerate(row):
            if not isinstance(cell, int) or cell < 0 or cell > 9:
                return False, f"Cell ({i},{j}) must be integer 0-9"
    
    # Check initial constraints for non-zero cells
    for i in range(9):
        for j in range(9):
            if grid[i][j] != 0:
                val = grid[i][j]
                grid[i][j] = 0  # Temporarily clear to check placement
                if not is_valid_placement(grid, i, j, val):
                    grid[i][j] = val  # Restore
                    return False, f"Invalid initial value {val} at ({i},{j})"
                grid[i][j] = val  # Restore
    
    return True, "Valid puzzle"

def validate_solution_completeness(grid):
    """Check if grid is completely filled with valid values."""
    for i in range(9):
        for j in range(9):
            if grid[i][j] == 0:
                return False
            if not is_valid_placement(grid, i, j, grid[i][j]):
                return False
    return True

def is_valid_placement(grid, row, col, num):
    """Check if placing num at (row, col) violates Sudoku constraints."""
    # Check row
    for j in range(9):
        if j != col and grid[row][j] == num:
            return False
    
    # Check column
    for i in range(9):
        if i != row and grid[i][col] == num:
            return False
    
    # Check 3x3 box
    box_row = (row // 3) * 3
    box_col = (col // 3) * 3
    for i in range(box_row, box_row + 3):
        for j in range(box_col, box_col + 3):
            if (i, j) != (row, col) and grid[i][j] == num:
                return False
    
    return True
