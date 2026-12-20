from typing import NamedTuple, Optional
from src.sudoku_puzzle import SudokuPuzzle

class SolverResult(NamedTuple):
    solved: bool
    puzzle: SudokuPuzzle


def solve_sudoku(puzzle: SudokuPuzzle) -> SolverResult:
    def find_empty(puz: SudokuPuzzle) -> Optional[tuple[int, int]]:
        for r in range(9):
            for c in range(9):
                if puz.grid[r][c] == 0:
                    return (r, c)
        return None

    def is_valid(puz: SudokuPuzzle, row: int, col: int, num: int) -> bool:
        # Check row
        if any(puz.grid[row][i] == num for i in range(9)):
            return False
        # Check column
        if any(puz.grid[i][col] == num for i in range(9)):
            return False
        # Check box
        box_row_start = (row // 3) * 3
        box_col_start = (col // 3) * 3
        for r in range(box_row_start, box_row_start + 3):
            for c in range(box_col_start, box_col_start + 3):
                if puz.grid[r][c] == num:
                    return False
        return True

    def backtrack(puz: SudokuPuzzle) -> bool:
        empty_pos = find_empty(puz)
        if not empty_pos:
            return True
        row, col = empty_pos
        for num in range(1, 10):
            if is_valid(puz, row, col, num):
                puz.grid[row][col] = num
                if backtrack(puz):
                    return True
                puz.grid[row][col] = 0
        return False

    puzzle_copy = puzzle.copy()
    solved = backtrack(puzzle_copy)
    return SolverResult(solved=solved, puzzle=puzzle_copy)
