from typing import Optional
from src.sudoku_puzzle import SudokuPuzzle
from src.sudoku_solution import SudokuSolution


def solve_sudoku(puzzle: SudokuPuzzle) -> Optional[SudokuSolution]:
    grid = [row[:] for row in puzzle.grid]

    def is_valid(r: int, c: int, val: int) -> bool:
        for i in range(9):
            if grid[r][i] == val:
                return False
            if grid[i][c] == val:
                return False
        start_row = (r // 3) * 3
        start_col = (c // 3) * 3
        for i in range(3):
            for j in range(3):
                if grid[start_row + i][start_col + j] == val:
                    return False
        return True

    def backtrack() -> bool:
        for i in range(9):
            for j in range(9):
                if grid[i][j] == 0:
                    for val in range(1, 10):
                        if is_valid(i, j, val):
                            grid[i][j] = val
                            if backtrack():
                                return True
                            grid[i][j] = 0
                    return False
        return True

    if backtrack():
        return SudokuSolution(grid)
    else:
        return None
