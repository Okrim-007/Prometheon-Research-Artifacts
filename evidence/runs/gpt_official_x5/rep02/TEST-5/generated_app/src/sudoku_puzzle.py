from typing import List, Optional

class SudokuPuzzle:
    def __init__(self, grid: List[List[Optional[int]]]):
        if len(grid) != 9 or any(len(row) != 9 for row in grid):
            raise ValueError("Grid must be 9x9.")
        for row in grid:
            for cell in row:
                if cell is not None and (not isinstance(cell, int) or not (1 <= cell <= 9)):
                    raise ValueError("Cells must be integers 1-9 or None.")
        self.grid = [row[:] for row in grid]

    def is_valid(self) -> bool:
        # Check rows
        for row in self.grid:
            if not self._is_unit_valid(row):
                return False
        # Check columns
        for col_idx in range(9):
            col = [self.grid[row_idx][col_idx] for row_idx in range(9)]
            if not self._is_unit_valid(col):
                return False
        # Check 3x3 boxes
        for box_row in range(3):
            for box_col in range(3):
                box = []
                for r in range(box_row * 3, box_row * 3 + 3):
                    for c in range(box_col * 3, box_col * 3 + 3):
                        box.append(self.grid[r][c])
                if not self._is_unit_valid(box):
                    return False
        return True

    @staticmethod
    def _is_unit_valid(unit: List[Optional[int]]) -> bool:
        nums = [x for x in unit if x is not None]
        return len(nums) == len(set(nums))

    def __str__(self) -> str:
        lines = []
        for i, row in enumerate(self.grid):
            line = ''
            for j, cell in enumerate(row):
                line += str(cell) if cell is not None else '.'
                if j in {2, 5}:
                    line += ' | '
                else:
                    line += ' '
            lines.append(line.rstrip())
            if i in {2, 5}:
                lines.append('-' * 21)
        return '\n'.join(lines)
