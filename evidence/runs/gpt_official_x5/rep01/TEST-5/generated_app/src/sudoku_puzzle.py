from typing import List, Optional

class SudokuPuzzle:
    def __init__(self, grid: Optional[List[List[int]]] = None):
        if grid is None:
            self.grid = [[0 for _ in range(9)] for _ in range(9)]
        else:
            if len(grid) != 9 or any(len(row) != 9 for row in grid):
                raise ValueError("Grid must be 9x9")
            for row in grid:
                for val in row:
                    if not (0 <= val <= 9):
                        raise ValueError("Grid values must be between 0 and 9 inclusive")
            self.grid = [list(row) for row in grid]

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

    def _is_unit_valid(self, unit: List[int]) -> bool:
        nums = [n for n in unit if n != 0]
        return len(nums) == len(set(nums))

    def is_solved(self) -> bool:
        for row in self.grid:
            if any(val == 0 for val in row):
                return False
        return self.is_valid()

    def copy(self) -> "SudokuPuzzle":
        return SudokuPuzzle([row[:] for row in self.grid])

    def __str__(self) -> str:
        lines = []
        for i, row in enumerate(self.grid):
            line = " ".join(str(val) if val != 0 else "." for val in row)
            lines.append(line)
        return "\n".join(lines)
