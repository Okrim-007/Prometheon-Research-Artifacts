import sys
from typing import Optional
from src.sudoku_puzzle import SudokuPuzzle
from src.solver import solve_sudoku
from src.persistence import save_puzzle, load_puzzle


def print_grid(grid: list[list[Optional[int]]]) -> None:
    for i, row in enumerate(grid):
        line = ''
        for j, cell in enumerate(row):
            line += str(cell) if cell is not None else '.'
            if j in {2, 5}:
                line += ' | '
        print(line)
        if i in {2, 5}:
            print('------+-------+------')

def main() -> None:
    args = sys.argv[1:]
    if len(args) == 0:
        print("Usage:")
        print("  python cli.py load <filename>  # Load puzzle from file")
        print("  python cli.py input            # Input puzzle manually")
        print("  python cli.py save <filename>  # Save last loaded/input puzzle")
        print("  python cli.py solve            # Solve last loaded/input puzzle")
        return

    # State to hold current puzzle
    current_puzzle: Optional[SudokuPuzzle] = None

    command = args[0].lower()

    if command == "load":
        if len(args) != 2:
            print("Error: load requires a filename")
            return
        filename = args[1]
        try:
            current_puzzle = load_puzzle(filename)
            print(f"Loaded puzzle from {filename}:")
            print_grid(current_puzzle.grid)
        except Exception as e:
            print(f"Failed to load puzzle: {e}")

    elif command == "input":
        print("Enter the Sudoku puzzle row by row.")
        print("Use digits 1-9 for known cells and '.' for empty cells.")
        grid = []
        try:
            for i in range(9):
                while True:
                    line = input(f"Row {i+1}: ").strip()
                    if len(line) == 9 and all(ch.isdigit() or ch == '.' for ch in line):
                        break
                    print("Invalid input. Enter exactly 9 characters using digits or '.'")
                row = [int(ch) if ch.isdigit() and ch != '0' else None for ch in line]
                grid.append(row)
            current_puzzle = SudokuPuzzle(grid)
            if not current_puzzle.is_valid():
                print("Warning: The entered puzzle is not valid according to Sudoku rules.")
            print("Puzzle entered:")
            print_grid(current_puzzle.grid)
        except Exception as e:
            print(f"Error processing input: {e}")

    elif command == "save":
        if len(args) != 2:
            print("Error: save requires a filename")
            return
        if current_puzzle is None:
            print("No puzzle loaded or input to save.")
            return
        filename = args[1]
        try:
            save_puzzle(current_puzzle, filename)
            print(f"Puzzle saved to {filename}")
        except Exception as e:
            print(f"Failed to save puzzle: {e}")

    elif command == "solve":
        if current_puzzle is None:
            print("No puzzle loaded or input to solve.")
            return
        if not current_puzzle.is_valid():
            print("The puzzle is invalid and cannot be solved.")
            return
        result = solve_sudoku(current_puzzle)
        if result.solved:
            print("Puzzle solved:")
            print_grid(result.solved_grid)
            print(f"Steps taken ({len(result.steps)}):")
            for step in result.steps:
                print(step)
        else:
            print("Puzzle could not be solved.")

    else:
        print(f"Unknown command: {command}")
        print("Use no arguments to see usage.")

if __name__ == "__main__":
    main()
