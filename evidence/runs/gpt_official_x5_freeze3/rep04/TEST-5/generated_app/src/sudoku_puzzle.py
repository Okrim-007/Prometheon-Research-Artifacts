from typing import List, Optional

class SudokuPuzzle:
    def __init__(self, grid: Optional[List[List[int]]] = None):
        if grid is None:
            self.grid = [[0 for _ in range(9)] for _ in range(9)]
        else:
            if len(grid) != 9 or any(len(row) != 9 for row in grid):
                raise ValueError("Grid must be a 9x9 list of lists")
            for row in grid:
                for val in row:
                    if not (0 <= val <= 9):
                        raise ValueError("Grid values must be integers from 0 to 9")
            self.grid = [row[:] for row in grid]

    def is_solved(self) -> bool:
        # Check if all cells are filled
        for row in self.grid:
            if any(cell == 0 for cell in row):
                return False

        # Check rows
        for row in self.grid:
            if len(set(row)) != 9:
                return False

        # Check columns
        for col in range(9):
            col_vals = [self.grid[row][col] for row in range(9)]
            if len(set(col_vals)) != 9:
                return False

        # Check 3x3 boxes
        for box_row in range(3):
            for box_col in range(3):
                vals = []
                for r in range(box_row * 3, box_row * 3 + 3):
                    for c in range(box_col * 3, box_col * 3 + 3):
                        vals.append(self.grid[r][c])
                if len(set(vals)) != 9:
                    return False

        return True

    def __str__(self) -> str:
        lines = []
        for i, row in enumerate(self.grid):
            line = ' '.join(str(num) if num != 0 else '.' for num in row)
            lines.append(line)
        return '\n'.join(lines)
