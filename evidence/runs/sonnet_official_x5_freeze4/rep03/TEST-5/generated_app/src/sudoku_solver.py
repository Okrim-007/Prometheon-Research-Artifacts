from typing import List, Tuple, Optional, Set


class SudokuGrid:
    def __init__(self, grid: List[List[int]]):
        if len(grid) != 9 or any(len(row) != 9 for row in grid):
            raise ValueError("Grid must be 9x9")
        self.grid = [row[:] for row in grid]
    
    def get(self, row: int, col: int) -> int:
        return self.grid[row][col]
    
    def set(self, row: int, col: int, value: int) -> None:
        self.grid[row][col] = value
    
    def is_empty(self, row: int, col: int) -> bool:
        return self.grid[row][col] == 0
    
    def copy(self) -> 'SudokuGrid':
        return SudokuGrid(self.grid)
    
    def to_list(self) -> List[List[int]]:
        return [row[:] for row in self.grid]


class SudokuSolver:
    def __init__(self, grid: SudokuGrid):
        self.grid = grid
    
    def is_valid(self, row: int, col: int, num: int) -> bool:
        for i in range(9):
            if self.grid.get(row, i) == num:
                return False
        
        for i in range(9):
            if self.grid.get(i, col) == num:
                return False
        
        box_row, box_col = 3 * (row // 3), 3 * (col // 3)
        for i in range(box_row, box_row + 3):
            for j in range(box_col, box_col + 3):
                if self.grid.get(i, j) == num:
                    return False
        
        return True
    
    def find_empty(self) -> Optional[Tuple[int, int]]:
        for i in range(9):
            for j in range(9):
                if self.grid.is_empty(i, j):
                    return (i, j)
        return None
    
    def solve(self) -> bool:
        empty = self.find_empty()
        if empty is None:
            return True
        
        row, col = empty
        for num in range(1, 10):
            if self.is_valid(row, col, num):
                self.grid.set(row, col, num)
                if self.solve():
                    return True
                self.grid.set(row, col, 0)
        
        return False


def validate_grid(grid: List[List[int]]) -> bool:
    if len(grid) != 9:
        return False
    for row in grid:
        if len(row) != 9:
            return False
        for cell in row:
            if not isinstance(cell, int) or cell < 0 or cell > 9:
                return False
    
    for i in range(9):
        row_nums = [grid[i][j] for j in range(9) if grid[i][j] != 0]
        if len(row_nums) != len(set(row_nums)):
            return False
    
    for j in range(9):
        col_nums = [grid[i][j] for i in range(9) if grid[i][j] != 0]
        if len(col_nums) != len(set(col_nums)):
            return False
    
    for box_r in range(3):
        for box_c in range(3):
            box_nums = []
            for i in range(box_r * 3, box_r * 3 + 3):
                for j in range(box_c * 3, box_c * 3 + 3):
                    if grid[i][j] != 0:
                        box_nums.append(grid[i][j])
            if len(box_nums) != len(set(box_nums)):
                return False
    
    return True


def solve_puzzle(grid: List[List[int]]) -> Optional[List[List[int]]]:
    if not validate_grid(grid):
        return None
    
    sudoku_grid = SudokuGrid(grid)
    solver = SudokuSolver(sudoku_grid)
    
    if solver.solve():
        return sudoku_grid.to_list()
    return None
