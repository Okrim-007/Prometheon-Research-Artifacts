from src.ui import get_puzzle_input, display_solution, display_error
from src.sudoku_puzzle import validate_grid
from src.solver import solve_puzzle
from src.persistence import save_puzzle, load_puzzle, save_solution, load_solution


def main() -> None:
    print("Sudoku Solver Application")
    filename = "puzzle.json"
    solution_file = "solution.json"

    puzzle = load_puzzle(filename)
    if puzzle is None:
        try:
            puzzle = get_puzzle_input()
        except Exception as e:
            display_error(f"Failed to get puzzle input: {e}")
            return
        if not validate_grid(puzzle.grid):
            display_error("Invalid puzzle grid.")
            return
        save_puzzle(puzzle, filename)

    result = solve_puzzle(puzzle)
    if result.solution is None:
        display_error("No solution found for the given puzzle.")
        return

    save_solution(result, solution_file)
    display_solution(result.solution)


if __name__ == "__main__":
    main()
