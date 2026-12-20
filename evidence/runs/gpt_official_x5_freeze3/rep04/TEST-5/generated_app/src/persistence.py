from typing import Optional
from src.sudoku_puzzle import SudokuPuzzle


def save_puzzle(puzzle: SudokuPuzzle, filename: str) -> None:
    with open(filename, 'w', encoding='utf-8') as f:
        for row in puzzle.grid:
            line = ''.join(str(num) if num != 0 else '.' for num in row)
            f.write(line + '\n')


def load_puzzle(filename: str) -> SudokuPuzzle:
    grid = []
    with open(filename, 'r', encoding='utf-8') as f:
        for line in f:
            line = line.strip()
            if len(line) != 9:
                raise ValueError(f"Invalid line length in puzzle file: {line}")
            row = []
            for ch in line:
                if ch == '.':
                    row.append(0)
                elif ch.isdigit() and 1 <= int(ch) <= 9:
                    row.append(int(ch))
                else:
                    raise ValueError(f"Invalid character in puzzle file: {ch}")
            grid.append(row)
    if len(grid) != 9:
        raise ValueError("Puzzle file must have exactly 9 lines")
    return SudokuPuzzle(grid)
