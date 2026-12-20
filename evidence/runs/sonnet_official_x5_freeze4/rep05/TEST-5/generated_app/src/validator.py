from typing import List

def validate_puzzle_input(grid: List[List[int]]) -> bool:
    """Validate that puzzle input meets basic Sudoku constraints."""
    if len(grid) != 9:
        return False
    
    for row in grid:
        if len(row) != 9:
            return False
        for cell in row:
            if not isinstance(cell, int) or cell < 0 or cell > 9:
                return False
    
    # Check for duplicates in rows, columns, and boxes
    for i in range(9):
        # Check row
        row_vals = [grid[i][j] for j in range(9) if grid[i][j] != 0]
        if len(row_vals) != len(set(row_vals)):
            return False
        
        # Check column
        col_vals = [grid[j][i] for j in range(9) if grid[j][i] != 0]
        if len(col_vals) != len(set(col_vals)):
            return False
    
    # Check 3x3 boxes
    for box_row in range(3):
        for box_col in range(3):
            box_vals = []
            for i in range(3):
                for j in range(3):
                    val = grid[box_row * 3 + i][box_col * 3 + j]
                    if val != 0:
                        box_vals.append(val)
            if len(box_vals) != len(set(box_vals)):
                return False
    
    return True

def validate_solution_completeness(grid: List[List[int]]) -> bool:
    """Validate that a solution is complete and correct."""
    # Check all cells are filled
    for row in grid:
        for cell in row:
            if cell == 0:
                return False
    
    # Check all constraints
    for i in range(9):
        # Check row
        row_vals = [grid[i][j] for j in range(9)]
        if len(set(row_vals)) != 9 or min(row_vals) != 1 or max(row_vals) != 9:
            return False
        
        # Check column
        col_vals = [grid[j][i] for j in range(9)]
        if len(set(col_vals)) != 9 or min(col_vals) != 1 or max(col_vals) != 9:
            return False
    
    # Check 3x3 boxes
    for box_row in range(3):
        for box_col in range(3):
            box_vals = []
            for i in range(3):
                for j in range(3):
                    box_vals.append(grid[box_row * 3 + i][box_col * 3 + j])
            if len(set(box_vals)) != 9 or min(box_vals) != 1 or max(box_vals) != 9:
                return False
    
    return True

def is_valid_placement(grid: List[List[int]], row: int, col: int, num: int) -> bool:
    """Check if placing num at (row, col) is valid."""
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
    for i in range(3):
        for j in range(3):
            if grid[box_row + i][box_col + j] == num:
                return False
    
    return True
