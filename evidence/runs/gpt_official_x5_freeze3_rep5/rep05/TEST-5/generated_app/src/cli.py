import sys
from src.sudoku_puzzle import SudokuPuzzle
from src.solver import solve_sudoku
from src.persistence import load_puzzle, save_puzzle


def print_menu() -> None:
    print("Sudoku Solver CLI")
    print("Commands:")
    print("  load <filename>  - Load puzzle from file")
    print("  save <filename>  - Save current puzzle to file")
    print("  show             - Display current puzzle")
    print("  solve            - Solve the current puzzle")
    print("  set r c v        - Set cell at row r col c to value v (1-based indices, v=0 to clear)")
    print("  clear            - Clear the puzzle")
    print("  exit             - Exit the program")


def main() -> None:
    puzzle = SudokuPuzzle()
    print_menu()

    while True:
        try:
            command = input("sudoku> ").strip()
        except EOFError:
            print()
            break
        if not command:
            continue
        parts = command.split()
        cmd = parts[0].lower()

        if cmd == 'exit':
            break

        elif cmd == 'load':
            if len(parts) != 2:
                print("Usage: load <filename>")
                continue
            filename = parts[1]
            try:
                puzzle = load_puzzle(filename)
                print(f"Loaded puzzle from {filename}")
            except Exception as e:
                print(f"Error loading puzzle: {e}")

        elif cmd == 'save':
            if len(parts) != 2:
                print("Usage: save <filename>")
                continue
            filename = parts[1]
            try:
                save_puzzle(puzzle, filename)
                print(f"Saved puzzle to {filename}")
            except Exception as e:
                print(f"Error saving puzzle: {e}")

        elif cmd == 'show':
            print(puzzle)

        elif cmd == 'solve':
            if not puzzle.is_valid():
                print("Current puzzle is invalid. Cannot solve.")
                continue
            print("Solving...")
            result = solve_sudoku(puzzle)
            if result.solved:
                print(f"Solved in {result.steps} steps:")
                print(result.solution)
                puzzle = result.solution
            else:
                print("No solution found.")

        elif cmd == 'set':
            if len(parts) != 4:
                print("Usage: set <row> <col> <value>")
                continue
            try:
                r = int(parts[1]) - 1
                c = int(parts[2]) - 1
                v = int(parts[3])
                if not (0 <= r < 9 and 0 <= c < 9 and 0 <= v <= 9):
                    raise ValueError
                puzzle.set(r, c, v)
            except ValueError:
                print("Invalid arguments. Row and col must be 1-9, value must be 0-9.")

        elif cmd == 'clear':
            puzzle = SudokuPuzzle()
            print("Puzzle cleared.")

        else:
            print(f"Unknown command: {cmd}")
            print_menu()

if __name__ == '__main__':
    main()
