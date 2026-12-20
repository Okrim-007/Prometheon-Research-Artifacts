from src.ui import get_user_puzzle_input, display_solution, display_error
from src.solver import validate_puzzle, solve_puzzle
from src.persistence import save_puzzle, save_solution
from src.entities import SudokuPuzzle, SudokuSolution


def main() -> None:
    try:
        puzzle = get_user_puzzle_input()
    except Exception as e:
        display_error(f"Failed to read puzzle input: {e}")
        return

    if not validate_puzzle(puzzle):
        display_error("Invalid puzzle input: violates Sudoku rules.")
        return

    solution = solve_puzzle(puzzle)
    if solution is None:
        display_error("Puzzle cannot be solved.")
        return

    try:
        save_puzzle(puzzle, 'last_puzzle.json')
        save_solution(solution, 'last_solution.json')
    except Exception as e:
        display_error(f"Failed to save puzzle or solution: {e}")
        return

    display_solution(solution)


if __name__ == "__main__":
    main()
