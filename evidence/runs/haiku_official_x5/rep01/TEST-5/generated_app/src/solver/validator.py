def validate_grid(grid):
    if not grid or len(grid) != 9:
        return False
    for row in grid:
        if len(row) != 9 or not all(isinstance(x, int) and 0 <= x <= 9 for x in row):
            return False
    return is_valid_state(grid)

def is_valid_state(grid):
    for i in range(9):
        for j in range(9):
            if grid[i][j] != 0:
                val = grid[i][j]
                grid[i][j] = 0
                if not is_safe(grid, i, j, val):
                    grid[i][j] = val
                    return False
                grid[i][j] = val
    return True

def check_conflicts(grid, row, col, num):
    return is_safe(grid, row, col, num)

def is_safe(grid, row, col, num):
    for j in range(9):
        if grid[row][j] == num:
            return False
    
    for i in range(9):
        if grid[i][col] == num:
            return False
    
    box_row, box_col = 3 * (row // 3), 3 * (col // 3)
    for i in range(box_row, box_row + 3):
        for j in range(box_col, box_col + 3):
            if grid[i][j] == num:
                return False
    
    return True
