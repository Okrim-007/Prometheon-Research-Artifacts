from typing import List, Optional

class SudokuPuzzle:
    def __init__(self, grid: Optional[List[List[int]]] = None):
        if grid is None:
            self.grid = [[0]*9 for _ in range(9)]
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
        for i in range(9):
            if not self._is_unit_valid(self.grid[i]):
                return False
        # Check columns
        for j in range(9):
            col = [self.grid[i][j] for i in range(9)]
            if not self._is_unit_valid(col):
                return False
        # Check 3x3 boxes
        for box_row in range(3):
            for box_col in range(3):
                box = [
                    self.grid[r][c]
                    for r in range(box_row*3, box_row*3 + 3)
                    for c in range(box_col*3, box_col*3 + 3)
                ]
                if not self._is_unit_valid(box):
                    return False
        return True

    @staticmethod
    def _is_unit_valid(unit: List[int]) -> bool:
        nums = [x for x in unit if x != 0]
        return len(nums) == len(set(nums))

    def copy(self) -> "SudokuPuzzle":
        return SudokuPuzzle([row[:] for row in self.grid])

    def __str__(self) -> str:
        lines = []
        for i, row in enumerate(self.grid):
            line = " ".join(str(num) if num != 0 else "." for num in row)
            lines.append(line)
        return "\n".join(lines)
