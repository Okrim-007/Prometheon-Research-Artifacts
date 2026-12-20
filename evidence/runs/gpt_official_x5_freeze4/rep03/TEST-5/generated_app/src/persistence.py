from typing import List, Optional
from src.sudoku_puzzle import SudokuPuzzle


def save_puzzle(puzzle: SudokuPuzzle, filename: str) -> None:
    with open(filename, "w", encoding="utf-8") as f:
        for row in puzzle.grid:
            line = ''.join(str(cell) if cell is not None else '.' for cell in row)
            f.write(line + "\n")


def load_puzzle(filename: str) -> SudokuPuzzle:
    grid: List[List[Optional[int]]] = []
    with open(filename, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if len(line) != 9:
                raise ValueError("Each line must have exactly 9 characters")
            row: List[Optional[int]] = []
            for ch in line:
                if ch == '.':
                    row.append(None)
                elif ch.isdigit() and 1 <= int(ch) <= 9:
                    row.append(int(ch))
                else:
                    raise ValueError("Invalid character in puzzle file")
            grid.append(row)
    if len(grid) != 9:
        raise ValueError("Puzzle file must have exactly 9 lines")
    return SudokuPuzzle(grid)
