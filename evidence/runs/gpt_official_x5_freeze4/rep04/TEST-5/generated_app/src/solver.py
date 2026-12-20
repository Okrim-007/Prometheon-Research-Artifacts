from typing import NamedTuple, Optional
from src.sudoku_puzzle import SudokuPuzzle

class SolverResult(NamedTuple):
    solved: bool
    puzzle: SudokuPuzzle


def solve_sudoku(puzzle: SudokuPuzzle) -> SolverResult:
    # Backtracking solver
    def find_empty(grid):
        for r in range(9):
            for c in range(9):
                if grid[r][c] == 0:
                    return r, c
        return None

    def is_valid(grid, row, col, num):
        # Check row
        if any(grid[row][j] == num for j in range(9)):
            return False
        # Check column
        if any(grid[i][col] == num for i in range(9)):
            return False
        # Check box
        box_row = (row // 3) * 3
        box_col = (col // 3) * 3
        for i in range(box_row, box_row + 3):
            for j in range(box_col, box_col + 3):
                if grid[i][j] == num:
                    return False
        return True

    def backtrack(grid):
        empty = find_empty(grid)
        if not empty:
            return True
        row, col = empty
        for num in range(1, 10):
            if is_valid(grid, row, col, num):
                grid[row][col] = num
                if backtrack(grid):
                    return True
                grid[row][col] = 0
        return False

    puzzle_copy = puzzle.copy()
    if not puzzle_copy.is_valid():
        return SolverResult(solved=False, puzzle=puzzle_copy)

    if backtrack(puzzle_copy.grid):
        return SolverResult(solved=True, puzzle=puzzle_copy)
    else:
        return SolverResult(solved=False, puzzle=puzzle_copy)
