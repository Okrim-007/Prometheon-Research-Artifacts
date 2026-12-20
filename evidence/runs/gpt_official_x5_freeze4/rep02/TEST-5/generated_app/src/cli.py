import sys
from src.sudoku_puzzle import SudokuPuzzle
from src.solver import solve_sudoku
from src.persistence import load_puzzle, save_puzzle


def print_usage():
    print("Usage:")
    print("  python cli.py load <inputfile> [outputfile]  # Load puzzle, solve, and optionally save")
    print("  python cli.py input                         # Input puzzle manually and solve")
    print("  python cli.py help                          # Show this help message")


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
                    if ch in '.0':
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


def main():
    args = sys.argv[1:]
    if not args or args[0] == 'help':
        print_usage()
        return

    if args[0] == 'load':
        if len(args) < 2:
            print("Error: input file path required.")
            print_usage()
            return
        input_path = args[1]
        output_path = args[2] if len(args) > 2 else None
        try:
            puzzle = load_puzzle(input_path)
        except Exception as e:
            print(f"Failed to load puzzle: {e}")
            return
        print("Loaded puzzle:")
        print(puzzle)
        if not puzzle.is_valid():
            print("Warning: The loaded puzzle is not valid.")
        result = solve_sudoku(puzzle)
        if result.solved:
            print("Puzzle solved:")
            print(result.puzzle)
            if output_path:
                try:
                    save_puzzle(result.puzzle, output_path)
                    print(f"Solved puzzle saved to {output_path}")
                except Exception as e:
                    print(f"Failed to save puzzle: {e}")
        else:
            print("Puzzle could not be solved.")

    elif args[0] == 'input':
        puzzle = input_puzzle()
        print("Input puzzle:")
        print(puzzle)
        if not puzzle.is_valid():
            print("Warning: The input puzzle is not valid.")
        result = solve_sudoku(puzzle)
        if result.solved:
            print("Puzzle solved:")
            print(result.puzzle)
        else:
            print("Puzzle could not be solved.")

    else:
        print(f"Unknown command: {args[0]}")
        print_usage()


if __name__ == '__main__':
    main()
