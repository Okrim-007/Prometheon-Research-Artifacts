from typing import List, Optional, NamedTuple
from src.sudoku_puzzle import SudokuPuzzle

class SolverResult(NamedTuple):
    solved: bool
    puzzle: SudokuPuzzle


def solve_sudoku(puzzle: SudokuPuzzle) -> SolverResult:
    grid = [row[:] for row in puzzle.grid]

    def find_empty() -> Optional[tuple[int, int]]:
        for r in range(9):
            for c in range(9):
                if grid[r][c] is None:
                    return (r, c)
        return None

    def is_valid(r: int, c: int, val: int) -> bool:
        # Check row
        if any(grid[r][j] == val for j in range(9)):
            return False
        # Check column
        if any(grid[i][c] == val for i in range(9)):
            return False
        # Check box
        box_r = (r // 3) * 3
        box_c = (c // 3) * 3
        for i in range(box_r, box_r + 3):
            for j in range(box_c, box_c + 3):
                if grid[i][j] == val:
                    return False
        return True

    def backtrack() -> bool:
        empty = find_empty()
        if not empty:
            return True
        r, c = empty
        for val in range(1, 10):
            if is_valid(r, c, val):
                grid[r][c] = val
                if backtrack():
                    return True
                grid[r][c] = None
        return False

    solved = backtrack()
    solved_puzzle = SudokuPuzzle(grid) if solved else puzzle
    return SolverResult(solved=solved, puzzle=solved_puzzle)
