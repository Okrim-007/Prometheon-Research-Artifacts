from typing import Optional
from src.sudoku_puzzle import SudokuPuzzle
from src.sudoku_solution import SudokuSolution


def get_sudoku_puzzle_input() -> SudokuPuzzle:
    print("Enter the Sudoku puzzle row by row.")
    print("Use 0 for empty cells. Each row should have 9 digits separated by spaces.")
    grid = []
    for i in range(9):
        while True:
            line = input(f"Row {i + 1}: ").strip()
            parts = line.split()
            if len(parts) != 9:
                print("Each row must have exactly 9 numbers.")
                continue
            try:
                row = [int(x) for x in parts]
            except ValueError:
                print("Please enter only integers between 0 and 9.")
                continue
            if any(x < 0 or x > 9 for x in row):
                print("Numbers must be between 0 and 9.")
                continue
            grid.append(row)
            break
    return SudokuPuzzle(grid)


def display_sudoku_solution(solution: Optional[SudokuSolution]) -> None:
    if solution is None:
        print("No solution found for the given puzzle.")
        return
    print("Solved Sudoku:")
    for i, row in enumerate(solution.grid):
        if i % 3 == 0 and i != 0:
            print("------+-------+------")
        row_str = " ".join(
            ("|" if j % 3 == 0 and j != 0 else "") + str(val) for j, val in enumerate(row)
        )
        print(row_str)
