from src.ui import get_sudoku_puzzle_input, display_sudoku_solution
from src.solver import solve_sudoku
from src.persistence import save_puzzle, load_puzzle, save_solution, load_solution


def main() -> None:
    print("Sudoku Solver Application")
    while True:
        print("Options:")
        print("1. Input a new puzzle")
        print("2. Load puzzle from file")
        print("3. Exit")
        choice = input("Choose an option (1-3): ").strip()
        if choice == '1':
            puzzle = get_sudoku_puzzle_input()
            save_puzzle(puzzle, "last_puzzle.json")
        elif choice == '2':
            try:
                puzzle = load_puzzle("last_puzzle.json")
                print("Puzzle loaded from last_puzzle.json")
            except Exception as e:
                print(f"Failed to load puzzle: {e}")
                continue
        elif choice == '3':
            print("Exiting.")
            break
        else:
            print("Invalid option. Try again.")
            continue

        solution = solve_sudoku(puzzle)
        if solution is not None:
            save_solution(solution, "last_solution.json")
        display_sudoku_solution(solution)


if __name__ == "__main__":
    main()
