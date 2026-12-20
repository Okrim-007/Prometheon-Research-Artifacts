from src.ui import input_puzzle, display_solution, display_error
from src.solver import solve_sudoku
from src.persistence import save_puzzle, load_puzzle
from src.entities import SudokuPuzzle


def main() -> None:
    print("Sudoku Solver Application")
    while True:
        print("Options:")
        print("1. Input new puzzle")
        print("2. Load puzzle from file")
        print("3. Exit")
        choice = input("Select option (1-3): ").strip()
        if choice == '1':
            puzzle = input_puzzle()
            if puzzle is None:
                display_error("Failed to input puzzle.")
                continue
        elif choice == '2':
            filename = input("Enter filename to load (e.g. puzzle.json): ").strip()
            puzzle = load_puzzle(filename)
            if puzzle is None:
                display_error(f"Failed to load puzzle from {filename}.")
                continue
            print(f"Puzzle loaded from {filename}.")
        elif choice == '3':
            print("Exiting application.")
            break
        else:
            print("Invalid option.")
            continue

        result = solve_sudoku(puzzle)
        display_solution(result)

        if result.solved:
            save_choice = input("Save solved puzzle? (y/n): ").strip().lower()
            if save_choice == 'y':
                filename = input("Enter filename to save (e.g. solved.json): ").strip()
                save_puzzle(result.puzzle, filename)
                print(f"Puzzle saved to {filename}.")

if __name__ == "__main__":
    main()
