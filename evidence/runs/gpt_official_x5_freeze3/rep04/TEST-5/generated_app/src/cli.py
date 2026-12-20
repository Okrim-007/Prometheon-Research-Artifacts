import sys
from src.sudoku_puzzle import SudokuPuzzle
from src.solver import Solver
from src.persistence import save_puzzle, load_puzzle


def main() -> None:
    args = sys.argv[1:]

    if not args:
        print("Usage: python cli.py <command> [args]\nCommands:\n  load <filename> - Load puzzle from file\n  save <filename> - Save current puzzle to file\n  solve - Solve the current puzzle\n  input - Input puzzle manually\n  print - Print current puzzle")
        return

    # We keep a puzzle in memory
    puzzle: SudokuPuzzle = SudokuPuzzle()

    while args:
        cmd = args.pop(0).lower()

        if cmd == 'load':
            if not args:
                print("Error: filename required for load")
                return
            filename = args.pop(0)
            try:
                puzzle = load_puzzle(filename)
                print(f"Puzzle loaded from {filename}:")
                print(puzzle)
            except Exception as e:
                print(f"Failed to load puzzle: {e}")
                return

        elif cmd == 'save':
            if not args:
                print("Error: filename required for save")
                return
            filename = args.pop(0)
            try:
                save_puzzle(puzzle, filename)
                print(f"Puzzle saved to {filename}")
            except Exception as e:
                print(f"Failed to save puzzle: {e}")
                return

        elif cmd == 'solve':
            solver = Solver(puzzle)
            if solver.solve():
                print("Puzzle solved:")
                print(puzzle)
            else:
                print("Puzzle cannot be solved.")

        elif cmd == 'input':
            print("Enter the puzzle row by row, use digits 1-9 and '.' for empty cells.")
            grid = []
            for i in range(9):
                while True:
                    line = input(f"Row {i+1}: ").strip()
                    if len(line) != 9 or any(ch not in '123456789.' for ch in line):
                        print("Invalid input. Please enter exactly 9 characters using digits 1-9 or '.'")
                        continue
                    row = [int(ch) if ch != '.' else 0 for ch in line]
                    grid.append(row)
                    break
            puzzle = SudokuPuzzle(grid)
            print("Puzzle input complete:")
            print(puzzle)

        elif cmd == 'print':
            print(puzzle)

        else:
            print(f"Unknown command: {cmd}")
            return
