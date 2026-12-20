from typing import List

class SudokuPuzzle:
    def __init__(self, grid: List[List[int]]):
        if not self._is_valid_grid(grid):
            raise ValueError("Invalid Sudoku puzzle grid")
        self.grid = grid

    @staticmethod
    def _is_valid_grid(grid: List[List[int]]) -> bool:
        if len(grid) != 9:
            return False
        for row in grid:
            if len(row) != 9:
                return False
            for cell in row:
                if not (0 <= cell <= 9):
                    return False
        return True
