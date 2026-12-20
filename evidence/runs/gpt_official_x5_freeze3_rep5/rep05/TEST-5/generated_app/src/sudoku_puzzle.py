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

    def get(self, row: int, col: int) -> int:
        return self.grid[row][col]

    def set(self, row: int, col: int, value: int) -> None:
        if not (0 <= value <= 9):
            raise ValueError("Value must be between 0 and 9 inclusive")
        self.grid[row][col] = value

    def is_valid(self) -> bool:
        # Check rows
        for r in range(9):
            if not self._is_unit_valid(self.grid[r]):
                return False
        # Check columns
        for c in range(9):
            col = [self.grid[r][c] for r in range(9)]
            if not self._is_unit_valid(col):
                return False
        # Check 3x3 blocks
        for br in range(3):
            for bc in range(3):
                block = [
                    self.grid[r][c]
                    for r in range(br*3, br*3 + 3)
                    for c in range(bc*3, bc*3 + 3)
                ]
                if not self._is_unit_valid(block):
                    return False
        return True

    @staticmethod
    def _is_unit_valid(unit: List[int]) -> bool:
        nums = [x for x in unit if x != 0]
        return len(nums) == len(set(nums))

    def is_solved(self) -> bool:
        for row in self.grid:
            if any(val == 0 for val in row):
                return False
        return self.is_valid()

    def copy(self) -> 'SudokuPuzzle':
        return SudokuPuzzle([row[:] for row in self.grid])

    def __str__(self) -> str:
        lines = []
        for r in range(9):
            line = []
            for c in range(9):
                val = self.grid[r][c]
                line.append(str(val) if val != 0 else '.')
                if c in {2, 5}:
                    line.append('|')
            lines.append(' '.join(line))
            if r in {2, 5}:
                lines.append('-'*21)
        return '\n'.join(lines)
