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
        # Check box
        box_row = (r // 3) * 3
        box_col = (c // 3) * 3
        for rr in range(box_row, box_row + 3):
            for cc in range(box_col, box_col + 3):
                if grid[rr][cc] == val:
                    return False
        return True

    def backtrack() -> bool:
        for i in range(9):
            for j in range(9):
                if grid[i][j] is None:
                    for val in range(1, 10):
                        if is_valid(i, j, val):
                            grid[i][j] = val
                            steps.append(f"Set cell ({i},{j}) to {val}")
                            if backtrack():
                                return True
                            grid[i][j] = None
                            steps.append(f"Backtrack on cell ({i},{j})")
                    return False
        return True

    solved = backtrack()
    return SolverResult(solved_grid=grid, solved=solved, steps=steps)
