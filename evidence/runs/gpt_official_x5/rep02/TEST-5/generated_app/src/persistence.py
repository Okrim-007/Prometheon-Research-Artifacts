from typing import Optional
from src.sudoku_puzzle import SudokuPuzzle


def save_puzzle(puzzle: SudokuPuzzle, filename: str) -> None:
    with open(filename, 'w', encoding='utf-8') as f:
        for row in puzzle.grid:
            line = ''.join(str(cell) if cell is not None else '.' for cell in row)
            f.write(line + '\n')


def load_puzzle(filename: str) -> Optional[SudokuPuzzle]:
    try:
        with open(filename, 'r', encoding='utf-8') as f:
            lines = f.readlines()
        if len(lines) != 9:
            return None
        grid = []
        for line in lines:
            line = line.strip()
            if len(line) != 9:
                return None
            row = []
            for ch in line:
                if ch == '.':
                    row.append(None)
                elif ch.isdigit() and 1 <= int(ch) <= 9:
                    row.append(int(ch))
                else:
                    return None
            grid.append(row)
        return SudokuPuzzle(grid)
    except (OSError, ValueError):
        return None
