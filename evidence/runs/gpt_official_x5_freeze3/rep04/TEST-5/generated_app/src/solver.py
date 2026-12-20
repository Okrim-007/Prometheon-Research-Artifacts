from typing import Optional
from src.sudoku_puzzle import SudokuPuzzle

class Solver:
    def __init__(self, puzzle: SudokuPuzzle):
        self.puzzle = puzzle

    def solve(self) -> bool:
        """Solves the puzzle in place using backtracking. Returns True if solved."""
        empty = self._find_empty()
        if not empty:
            return True  # Puzzle solved
        row, col = empty

        for num in range(1, 10):
            if self._is_valid(num, row, col):
                self.puzzle.grid[row][col] = num

                if self.solve():
                    return True

                self.puzzle.grid[row][col] = 0

        return False

    def _find_empty(self) -> Optional[tuple[int, int]]:
        for r in range(9):
            for c in range(9):
                if self.puzzle.grid[r][c] == 0:
                    return (r, c)
        return None

    def _is_valid(self, num: int, row: int, col: int) -> bool:
        # Check row
        if any(self.puzzle.grid[row][c] == num for c in range(9)):
            return False

        # Check column
        if any(self.puzzle.grid[r][col] == num for r in range(9)):
            return False

        # Check 3x3 box
        box_row_start = (row // 3) * 3
        box_col_start = (col // 3) * 3
        for r in range(box_row_start, box_row_start + 3):
            for c in range(box_col_start, box_col_start + 3):
                if self.puzzle.grid[r][c] == num:
                    return False

        return True
