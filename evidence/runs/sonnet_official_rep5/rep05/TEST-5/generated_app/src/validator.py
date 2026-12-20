def validate_puzzle_input(grid):
    if len(grid) != 9:
        return False
    
    for row in grid:
        if len(row) != 9:
            return False
        for cell in row:
            if not isinstance(cell, int) or cell < 0 or cell > 9:
                return False
    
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

def is_valid_placement(grid, row, col, num):
    for j in range(9):
        if grid[row][j] == num:
            return False
    
    for i in range(9):
        if grid[i][col] == num:
            return False
    
    box_row = (row // 3) * 3
    box_col = (col // 3) * 3
    for i in range(box_row, box_row + 3):
        for j in range(box_col, box_col + 3):
            if grid[i][j] == num:
                return False
    
    return True

def is_complete_solution(grid):
    for i in range(9):
        for j in range(9):
            if grid[i][j] == 0:
                return False
    
    for i in range(9):
        row_set = set()
        col_set = set()
        for j in range(9):
            if grid[i][j] in row_set:
                return False
            row_set.add(grid[i][j])
            
            if grid[j][i] in col_set:
                return False
            col_set.add(grid[j][i])
    
    for box_r in range(0, 9, 3):
        for box_c in range(0, 9, 3):
            box_set = set()
            for i in range(box_r, box_r + 3):
                for j in range(box_c, box_c + 3):
                    if grid[i][j] in box_set:
                        return False
                    box_set.add(grid[i][j])
    
    return True
