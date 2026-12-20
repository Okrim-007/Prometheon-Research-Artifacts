from typing import Optional
from src.sudoku_puzzle import SudokuPuzzle


def load_puzzle(filename: str) -> SudokuPuzzle:
    grid = []
    with open(filename, 'r', encoding='utf-8') as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            row = []
            for ch in line:
                if ch in '123456789':
                    row.append(int(ch))
                elif ch in '.0':
                    row.append(0)
            if len(row) != 9:
                raise ValueError(f"Invalid row length in file {filename}")
            grid.append(row)
    if len(grid) != 9:
        raise ValueError(f"Invalid number of rows in file {filename}")
    return SudokuPuzzle(grid)


def save_puzzle(puzzle: SudokuPuzzle, filename: str) -> None:
    with open(filename, 'w', encoding='utf-8') as f:
        for row in puzzle.grid:
            line = ''.join(str(num) if num != 0 else '.' for num in row)
            f.write(line + '\n')
