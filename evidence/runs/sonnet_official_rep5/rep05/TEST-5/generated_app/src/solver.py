from validator import is_valid_placement

def solve_sudoku(grid):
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
    for i in range(9):
        for j in range(9):
            if grid[i][j] == 0:
                return (i, j)
    return None
