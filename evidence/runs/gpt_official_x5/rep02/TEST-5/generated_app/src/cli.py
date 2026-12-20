import sys
from typing import Optional
from src.sudoku_puzzle import SudokuPuzzle
from src.solver import solve_sudoku
from src.persistence import save_puzzle, load_puzzle


def read_puzzle_from_input() -> Optional[SudokuPuzzle]:
    print("Enter the Sudoku puzzle row by row.")
    print("Use digits 1-9 for known cells and '.' for empty cells.")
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
                if ch == '.':
                    row.append(None)
                elif ch.isdigit() and 1 <= int(ch) <= 9:
                    row.append(int(ch))
                else:
                    print("Invalid character detected. Use digits 1-9 or '.' only.")
                    valid = False
                    break
            if valid:
                grid.append(row)
                break
    try:
        puzzle = SudokuPuzzle(grid)
        if not puzzle.is_valid():
            print("The entered puzzle is invalid (conflicts detected).")
            return None
        return puzzle
    except ValueError as e:
        print(f"Error: {e}")
        return None


def main() -> None:
    print("Sudoku Solver CLI")
    while True:
        print("Options:")
        print("  1. Input puzzle manually")
        print("  2. Load puzzle from file")
        print("  3. Exit")
        choice = input("Choose an option (1-3): ").strip()
        if choice == '1':
            puzzle = read_puzzle_from_input()
            if puzzle is None:
                continue
        elif choice == '2':
            filename = input("Enter filename to load puzzle from: ").strip()
            puzzle = load_puzzle(filename)
            if puzzle is None:
                print("Failed to load puzzle from file or file invalid.")
                continue
            if not puzzle.is_valid():
                print("Loaded puzzle is invalid (conflicts detected).")
                continue
        elif choice == '3':
            print("Exiting.")
            break
        else:
            print("Invalid option.")
            continue

        print("Puzzle to solve:")
        print(puzzle)

        result = solve_sudoku(puzzle)
        if result.solved:
            print("Puzzle solved successfully:")
            print(result.puzzle)
            save_choice = input("Save solved puzzle to file? (y/n): ").strip().lower()
            if save_choice == 'y':
                filename = input("Enter filename to save solved puzzle: ").strip()
                try:
                    save_puzzle(result.puzzle, filename)
                    print(f"Puzzle saved to {filename}")
                except Exception as e:
                    print(f"Failed to save puzzle: {e}")
        else:
            print("Failed to solve the puzzle.")

        cont = input("Solve another puzzle? (y/n): ").strip().lower()
        if cont != 'y':
            print("Goodbye.")
            break
