from typing import List
from src.sudoku_grid import SudokuGrid

class UserInput:
    @staticmethod
    def parse_input(input_lines: List[str]) -> SudokuGrid:
        if len(input_lines) != SudokuGrid.SIZE:
            raise ValueError(f"Expected {SudokuGrid.SIZE} lines of input")
        grid = []
        for line in input_lines:
            line = line.strip()
            if len(line) != SudokuGrid.SIZE:
                raise ValueError(f"Each line must have exactly {SudokuGrid.SIZE} characters")
            row = []
            for ch in line:
                if ch == '.' or ch == '0':
                    row.append(0)
                elif ch.isdigit() and 1 <= int(ch) <= 9:
                    row.append(int(ch))
                else:
                    raise ValueError(f"Invalid character in input: {ch}")
            grid.append(row)
        sudoku_grid = SudokuGrid(grid)
        if not sudoku_grid.is_valid_grid():
            raise ValueError("Input grid is not valid")
        return sudoku_grid
