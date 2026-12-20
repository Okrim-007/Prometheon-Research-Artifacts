from typing import Optional
from src.sudoku_puzzle import SudokuPuzzle


def load_puzzle(filepath: str) -> SudokuPuzzle:
    """Load a Sudoku puzzle from a plain text file.
    The file format is 9 lines of 9 characters each, digits 1-9 or '.' for empty."""
    grid = []
    with open(filepath, 'r', encoding='utf-8') as f:
        lines = f.readlines()
    if len(lines) != 9:
        raise ValueError("Puzzle file must have exactly 9 lines")
    for line in lines:
        line = line.strip()
        if len(line) != 9:
            raise ValueError("Each line must have exactly 9 characters")
        row = []
        for ch in line:
            if ch == '.':
                row.append(0)
            elif ch.isdigit() and 1 <= int(ch) <= 9:
                row.append(int(ch))
            else:
                raise ValueError("Invalid character in puzzle file: " + ch)
        grid.append(row)
    return SudokuPuzzle(grid)


def save_puzzle(puzzle: SudokuPuzzle, filepath: str) -> None:
    """Save a Sudoku puzzle to a plain text file.
    The file format is 9 lines of 9 characters each, digits 1-9 or '.' for empty."""
    with open(filepath, 'w', encoding='utf-8') as f:
        for row in puzzle.grid:
            line = ''.join(str(val) if val != 0 else '.' for val in row)
            f.write(line + '\n')
