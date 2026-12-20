from typing import Optional
from src.solver import solve_puzzle, validate_puzzle
from src.entities import SudokuPuzzle, SudokuSolution


def get_user_puzzle_input() -> SudokuPuzzle:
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
    return SudokuPuzzle(grid)


def display_solution(solution: SudokuSolution) -> None:
    print("Solved Sudoku:")
    grid = solution.to_list()
    for r in range(9):
        if r % 3 == 0 and r != 0:
            print("------+-------+------")
        row_str = ""
        for c in range(9):
            if c % 3 == 0 and c != 0:
                row_str += "| "
            row_str += str(grid[r][c]) + " "
        print(row_str.strip())


def display_error(message: str) -> None:
    print(f"Error: {message}")
