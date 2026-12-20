import sys
from src.sudoku_grid import SudokuGrid
from src.solver import Solver

def parse_puzzle(lines: list[str]) -> SudokuGrid:
    cells = []
    for line in lines:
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
            raise ValueError("Each line must have 9 digits or dots/zeros.")
        cells.append(row)
    if len(cells) != 9:
        raise ValueError("Input must have 9 lines of puzzle data.")
    return SudokuGrid(cells)


def main() -> None:
    print("Enter the Sudoku puzzle, 9 lines with 9 digits (1-9) or '.'/0 for empty cells:")
    input_lines = []
    for _ in range(9):
        line = sys.stdin.readline()
        if not line:
            print("Insufficient input lines.")
            return
        input_lines.append(line)

    try:
        grid = parse_puzzle(input_lines)
    except ValueError as e:
        print(f"Error parsing puzzle: {e}")
        return

    print("Initial puzzle:")
    print(grid)

    solver = Solver(grid)
    if solver.solve():
        print("\nSolved puzzle:")
        print(grid)
    else:
        print("\nNo solution found for the given puzzle.")

if __name__ == "__main__":
    main()
