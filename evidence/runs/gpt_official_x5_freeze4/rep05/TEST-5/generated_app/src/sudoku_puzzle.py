from typing import List, Optional

class SudokuPuzzle:
    def __init__(self, grid: List[List[Optional[int]]]):
        self.grid = grid


def validate_grid(grid: List[List[Optional[int]]]) -> bool:
    """Validate that the grid is 9x9 and contains only digits 1-9 or None."""
    if len(grid) != 9:
        return False
    for row in grid:
        if len(row) != 9:
            return False
        for cell in row:
            if cell is not None:
                if not (1 <= cell <= 9):
                    return False
    return True
