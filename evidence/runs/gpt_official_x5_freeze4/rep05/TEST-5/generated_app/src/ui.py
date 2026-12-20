from typing import List, Optional
from src.sudoku_puzzle import SudokuPuzzle, validate_grid


def get_puzzle_input() -> SudokuPuzzle:
    print("Enter the Sudoku puzzle row by row.")
    print("Use digits 1-9 for known cells and 0 or . for empty cells.")
    grid: List[List[Optional[int]]] = []
    for i in range(9):
        while True:
            line = input(f"Row {i + 1}: ").strip()
            if len(line) != 9:
                print("Each row must have exactly 9 characters.")
                continue
            row: List[Optional[int]] = []
            valid = True
            for ch in line:
                if ch in '0.':
                    row.append(None)
                elif ch.isdigit() and 1 <= int(ch) <= 9:
                    row.append(int(ch))
                else:
                    print("Invalid character detected. Use digits 1-9 or 0/.")
                    valid = False
                    break
            if not valid:
                continue
            grid.append(row)
            break
    if not validate_grid(grid):
        raise ValueError("Invalid puzzle grid.")
    return SudokuPuzzle(grid)


def display_solution(puzzle: SudokuPuzzle) -> None:
    print("Solved Sudoku Puzzle:")
    for row in puzzle.grid:
        print(' '.join(str(cell) if cell is not None else '.' for cell in row))


def display_error(message: str) -> None:
    print(f"Error: {message}")
