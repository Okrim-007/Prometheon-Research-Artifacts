from typing import List, Optional
from src.sudoku_puzzle import SudokuPuzzle
from src.solver_result import SolverResult


def solve_sudoku(puzzle: SudokuPuzzle) -> SolverResult:
    grid = [row[:] for row in puzzle.grid]
    steps = []

    def is_valid(r: int, c: int, val: int) -> bool:
        # Check row
        for col in range(9):
            if grid[r][col] == val:
                return False
        # Check column
        for row in range(9):
            if grid[row][c] == val:
                return False
        # Check 3x3 box
        box_row_start = (r // 3) * 3
        box_col_start = (c // 3) * 3
        for rr in range(box_row_start, box_row_start + 3):
            for cc in range(box_col_start, box_col_start + 3):
                if grid[rr][cc] == val:
                    return False
        return True

    def find_empty() -> Optional[tuple[int, int]]:
        for i in range(9):
            for j in range(9):
                if grid[i][j] == 0:
                    return (i, j)
        return None

    def backtrack() -> bool:
        empty = find_empty()
        if not empty:
            return True
        r, c = empty
        for val in range(1, 10):
            if is_valid(r, c, val):
                grid[r][c] = val
                steps.append(f"Set cell ({r},{c}) to {val}")
                if backtrack():
                    return True
                grid[r][c] = 0
                steps.append(f"Backtrack on cell ({r},{c}) from {val}")
        return False

    success = backtrack()
    return SolverResult(grid, steps, success)
