def validate_grid(grid):
    if not grid or len(grid) != 9:
        return False
    for row in grid:
        if len(row) != 9:
            return False
        for cell in row:
            if not isinstance(cell, int) or cell < 0 or cell > 9:
                return False
    return True

def is_valid_initial_state(grid):
    if not validate_grid(grid):
        return False
    for i in range(9):
        for j in range(9):
            if grid[i][j] != 0:
                original = grid[i][j]
                grid[i][j] = 0
                if not is_valid_placement(grid, i, j, original):
                    grid[i][j] = original
                    return False
                grid[i][j] = original
    return True

def is_valid_placement(grid, row, col, num):
    for j in range(9):
        if j != col and grid[row][j] == num:
            return False
    for i in range(9):
        if i != row and grid[i][col] == num:
            return False
    box_row, box_col = 3 * (row // 3), 3 * (col // 3)
    for i in range(box_row, box_row + 3):
        for j in range(box_col, box_col + 3):
            if (i != row or j != col) and grid[i][j] == num:
                return False
    return True

def check_conflicts(grid):
    conflicts = []
    for i in range(9):
        for j in range(9):
            if grid[i][j] != 0:
                num = grid[i][j]
                grid[i][j] = 0
                if not is_valid_placement(grid, i, j, num):
                    conflicts.append((i, j))
                grid[i][j] = num
    return conflicts
