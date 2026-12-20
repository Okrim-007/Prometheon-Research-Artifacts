import sys
from src.sudoku_puzzle import SudokuPuzzle
from src.solver import solve_sudoku
from src.persistence import load_puzzle, save_puzzle


def print_puzzle(puzzle: SudokuPuzzle) -> None:
    print("Current Sudoku Puzzle:")
    for r, row in enumerate(puzzle.grid):
        line = ""
        for c, val in enumerate(row):
            ch = str(val) if val != 0 else "."
            line += ch + (" " if (c + 1) % 3 != 0 or c == 8 else "  ")
        print(line)
        if (r + 1) % 3 == 0 and r != 8:
            print()


def input_puzzle() -> SudokuPuzzle:
    print("Enter the Sudoku puzzle row by row.")
    print("Use digits 1-9 for known cells and '.' or '0' for empty cells.")
    grid = []
    for i in range(9):
        while True:
            line = input(f"Row {i+1}: ").strip()
            if len(line) != 9:
                print("Each row must have exactly 9 characters.")
                continue
            try:
                row = []
                for ch in line:
                    if ch == "." or ch == "0":
                        row.append(0)
                    elif ch.isdigit() and 1 <= int(ch) <= 9:
                        row.append(int(ch))
                    else:
                        raise ValueError
                grid.append(row)
                break
            except ValueError:
                print("Invalid characters in row. Use digits 1-9 or '.' or '0'.")
    return SudokuPuzzle(grid)


def main() -> None:
    print("Sudoku Solver CLI")
    puzzle: SudokuPuzzle | None = None

    while True:
        print()
        print("Options:")
        print("  1. Input puzzle manually")
        print("  2. Load puzzle from file")
        print("  3. Save current puzzle to file")
        print("  4. Solve current puzzle")
        print("  5. Show current puzzle")
        print("  6. Exit")
        choice = input("Choose an option (1-6): ").strip()

        if choice == "1":
            puzzle = input_puzzle()
            print("Puzzle input complete.")

        elif choice == "2":
            filename = input("Enter filename to load: ").strip()
            try:
                puzzle = load_puzzle(filename)
                print(f"Puzzle loaded from {filename}.")
            except Exception as e:
                print(f"Failed to load puzzle: {e}")

        elif choice == "3":
            if puzzle is None:
                print("No puzzle to save.")
                continue
            filename = input("Enter filename to save: ").strip()
            try:
                save_puzzle(puzzle, filename)
                print(f"Puzzle saved to {filename}.")
            except Exception as e:
                print(f"Failed to save puzzle: {e}")

        elif choice == "4":
            if puzzle is None:
                print("No puzzle loaded or input.")
                continue
            if not puzzle.is_valid():
                print("Current puzzle is invalid. Please check the input.")
                continue
            print("Solving puzzle...")
            from src.solver import solve_sudoku
            result = solve_sudoku(puzzle)
            if result.solved:
                print("Puzzle solved successfully.")
                puzzle = SudokuPuzzle(result.solution)
                print_puzzle(puzzle)
            else:
                print("Puzzle could not be solved.")
            print("Steps taken:")
            for step in result.steps:
                print(" - " + step)

        elif choice == "5":
            if puzzle is None:
                print("No puzzle loaded or input.")
            else:
                print_puzzle(puzzle)

        elif choice == "6":
            print("Exiting.")
            break

        else:
            print("Invalid option. Please choose 1-6.")

if __name__ == "__main__":
    main()
