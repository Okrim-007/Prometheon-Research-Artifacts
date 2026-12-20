from typing import List
from src.sudoku_puzzle import SudokuPuzzle


def load_puzzle(filepath: str) -> SudokuPuzzle:
    grid: List[List[int]] = []
    with open(filepath, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            row = []
            for ch in line:
                if ch in "0123456789.":
                    if ch == ".":
                        row.append(0)
                    else:
                        row.append(int(ch))
            if len(row) != 9:
                raise ValueError(f"Invalid row length in puzzle file: {line}")
            grid.append(row)
    if len(grid) != 9:
        raise ValueError("Puzzle file must have exactly 9 rows")
    return SudokuPuzzle(grid)


def save_puzzle(puzzle: SudokuPuzzle, filepath: str) -> None:
    with open(filepath, "w", encoding="utf-8") as f:
        for row in puzzle.grid:
            line = "".join(str(num) if num != 0 else "." for num in row)
            f.write(line + "\n")
