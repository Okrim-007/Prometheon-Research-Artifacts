from typing import List

class SudokuSolution:
    def __init__(self, grid: List[List[int]]):
        if not self._is_valid_solution(grid):
            raise ValueError("Invalid Sudoku solution grid")
        self.grid = grid

    @staticmethod
    def _is_valid_solution(grid: List[List[int]]) -> bool:
        if len(grid) != 9:
            return False
        for row in grid:
            if len(row) != 9:
                return False
            for cell in row:
                if not (1 <= cell <= 9):
                    return False
        return True
