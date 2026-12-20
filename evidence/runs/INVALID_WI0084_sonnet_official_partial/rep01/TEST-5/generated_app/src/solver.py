from src.validator import is_valid_placement

def find_empty_cell(grid):
    for i in range(9):
        for j in range(9):
            if grid[i][j] == 0:
                return i, j
    return None

def is_safe(grid, row, col, num):
    return is_valid_placement(grid, row, col, num)

def solve_sudoku(grid, max_iterations=1000000):
    iteration_count = [0]
    
    def backtrack():
        iteration_count[0] += 1
        if iteration_count[0] > max_iterations:
            return False
        
        empty = find_empty_cell(grid)
        if empty is None:
            return True
        
        row, col = empty
        for num in range(1, 10):
            if is_safe(grid, row, col, num):
                grid[row][col] = num
                if backtrack():
                    return True
                grid[row][col] = 0
        return False
    
    return backtrack()
