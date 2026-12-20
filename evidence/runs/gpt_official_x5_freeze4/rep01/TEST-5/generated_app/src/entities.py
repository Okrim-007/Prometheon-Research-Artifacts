from typing import List, Optional

class SudokuPuzzle:
    def __init__(self, grid: List[List[Optional[int]]]):
        if len(grid) != 9 or any(len(row) != 9 for row in grid):
            raise ValueError("Puzzle grid must be 9x9.")
        for row in grid:
            for cell in row:
                if cell is not None and (cell < 1 or cell > 9):
                    raise ValueError("Puzzle cells must be None or integers 1-9.")
        self.grid = grid

    def to_list(self) -> List[List[Optional[int]]]:
        return self.grid

    @classmethod
    def from_list(cls, data: List[List[Optional[int]]]):
        return cls(data)

class SudokuSolution:
    def __init__(self, grid: List[List[int]]):
        if len(grid) != 9 or any(len(row) != 9 for row in grid):
            raise ValueError("Solution grid must be 9x9.")
        for row in grid:
            for cell in row:
                if not (1 <= cell <= 9):
                    raise ValueError("Solution cells must be integers 1-9.")
        self.grid = grid

    def to_list(self) -> List[List[int]]:
        return self.grid

    @classmethod
    def from_list(cls, data: List[List[int]]):
        return cls(data)
