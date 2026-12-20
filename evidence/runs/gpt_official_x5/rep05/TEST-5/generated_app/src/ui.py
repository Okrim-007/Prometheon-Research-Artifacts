from typing import Optional
from src.solver import solve_sudoku
from src.persistence import save_puzzle, load_puzzle
from src.entities import SudokuPuzzle, SolverResult


def input_puzzle() -> Optional[SudokuPuzzle]:
    print("Enter the Sudoku puzzle row by row.")
    print("Use digits 1-9 for known cells and 0 or . for empty cells.")
    grid = []
    for i in range(9):
        while True:
            line = input(f"Row {i+1}: ").strip()
            if len(line) != 9:
                print("Each row must have exactly 9 characters.")
                continue
            row = []
            valid = True
            for ch in line:
                if ch in '123456789':
                    row.append(int(ch))
                elif ch in '0.':
                    row.append(None)
                else:
                    print("Invalid character detected. Use digits 1-9, 0 or . only.")
                    valid = False
                    break
            if valid:
                grid.append(row)
                break
    try:
        puzzle = SudokuPuzzle(grid)
        return puzzle
    except ValueError as e:
        print(f"Invalid puzzle input: {e}")
        return None


def display_solution(result: SolverResult) -> None:
    if not result.solved:
        print("No solution found:", result.message)
        return
    print("Solved Sudoku Puzzle:")
    for row in result.puzzle.grid:
        print(' '.join(str(cell) if cell is not None else '.' for cell in row))


def display_error(message: str) -> None:
    print(f"Error: {message}")
