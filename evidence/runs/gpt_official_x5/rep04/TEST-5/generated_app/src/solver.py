from typing import List, Set, Tuple
from src.sudoku_grid import SudokuGrid

class Solver:
    def __init__(self, grid: SudokuGrid):
        self.grid = grid

    def solve(self) -> bool:
        """Solve the Sudoku puzzle using deterministic backtracking."""
        empty = self._find_empty()
        if not empty:
            return True  # Puzzle solved
        row, col = empty

        for candidate in self._find_candidates(row, col):
            self.grid.set_cell(row, col, candidate)
            if self.grid.is_valid:
                if self.solve():
                    return True
            self.grid.set_cell(row, col, 0)
        return False

    def _find_empty(self) -> Tuple[int, int] | None:
        for r in range(9):
            for c in range(9):
                if self.grid.get_cell(r, c) == 0:
                    return (r, c)
        return None

    def _find_candidates(self, row: int, col: int) -> Set[int]:
        if self.grid.get_cell(row, col) != 0:
            return set()

        used = set()
        # Row
        used.update(self.grid.cells[row])
        # Column
        used.update(self.grid.cells[r][col] for r in range(9))
        # Block
        block_row = (row // 3) * 3
        block_col = (col // 3) * 3
        for r in range(block_row, block_row + 3):
            for c in range(block_col, block_col + 3):
                used.add(self.grid.get_cell(r, c))

        candidates = set(range(1, 10)) - used
        return candidates

    def is_solved(self) -> bool:
        return self.grid.is_complete and self.grid.is_valid
