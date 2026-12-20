from typing import List, Optional

class SudokuGrid:
    SIZE = 9
    BOX_SIZE = 3

    def __init__(self, grid: Optional[List[List[int]]] = None):
        if grid is None:
            self.grid = [[0 for _ in range(self.SIZE)] for _ in range(self.SIZE)]
        else:
            if len(grid) != self.SIZE or any(len(row) != self.SIZE for row in grid):
                raise ValueError(f"Grid must be {self.SIZE}x{self.SIZE}")
            for row in grid:
                for val in row:
                    if not (0 <= val <= 9):
                        raise ValueError("Grid values must be integers from 0 to 9")
            self.grid = [list(row) for row in grid]

    def get_row(self, row: int) -> List[int]:
        return self.grid[row]

    def get_col(self, col: int) -> List[int]:
        return [self.grid[r][col] for r in range(self.SIZE)]

    def get_box(self, box_row: int, box_col: int) -> List[int]:
        start_row = box_row * self.BOX_SIZE
        start_col = box_col * self.BOX_SIZE
        return [
            self.grid[r][c]
            for r in range(start_row, start_row + self.BOX_SIZE)
            for c in range(start_col, start_col + self.BOX_SIZE)
        ]

    def is_valid_value(self, row: int, col: int, val: int) -> bool:
        if val == 0:
            return True
        if val in self.get_row(row):
            return False
        if val in self.get_col(col):
            return False
        box_row = row // self.BOX_SIZE
        box_col = col // self.BOX_SIZE
        if val in self.get_box(box_row, box_col):
            return False
        return True

    def is_valid_grid(self) -> bool:
        for r in range(self.SIZE):
            for c in range(self.SIZE):
                val = self.grid[r][c]
                if val != 0:
                    # Temporarily clear the cell to check validity
                    self.grid[r][c] = 0
                    if not self.is_valid_value(r, c, val):
                        self.grid[r][c] = val
                        return False
                    self.grid[r][c] = val
        return True

    def copy(self) -> 'SudokuGrid':
        return SudokuGrid([row[:] for row in self.grid])

    def __str__(self) -> str:
        lines = []
        for r in range(self.SIZE):
            line = []
            for c in range(self.SIZE):
                val = self.grid[r][c]
                line.append(str(val) if val != 0 else '.')
            lines.append(' '.join(line))
        return '\n'.join(lines)
