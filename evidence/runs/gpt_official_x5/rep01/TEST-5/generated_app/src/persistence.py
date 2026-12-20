from typing import List
from src.sudoku_puzzle import SudokuPuzzle


def load_puzzle(filepath: str) -> SudokuPuzzle:
    grid: List[List[int]] = []
    with open(filepath, "r", encoding="utf-8") as f:
        lines = [line.strip() for line in f if line.strip()]
        if len(lines) != 9:
            raise ValueError("Puzzle file must have exactly 9 lines")
        for line in lines:
            if len(line) != 9:
                raise ValueError("Each line must have exactly 9 characters")
            row = []
            for ch in line:
                if ch == "." or ch == "0":
                    row.append(0)
                elif ch.isdigit() and 1 <= int(ch) <= 9:
                    row.append(int(ch))
                else:
                    raise ValueError(f"Invalid character in puzzle file: {ch}")
            grid.append(row)
    return SudokuPuzzle(grid)


def save_puzzle(puzzle: SudokuPuzzle, filepath: str) -> None:
    with open(filepath, "w", encoding="utf-8") as f:
        for row in puzzle.grid:
            line = "".join(str(val) if val != 0 else "." for val in row)
            f.write(line + "\n")
