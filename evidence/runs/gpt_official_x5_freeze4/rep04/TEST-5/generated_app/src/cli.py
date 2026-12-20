import sys
from src.sudoku_puzzle import SudokuPuzzle
from src.solver import solve_sudoku, SolverResult
from src.persistence import load_puzzle, save_puzzle


def main() -> None:
    if len(sys.argv) < 2:
        print("Usage: python cli.py <puzzle_file> [<solution_output_file>]")
        sys.exit(1)

    puzzle_file = sys.argv[1]
    solution_file = sys.argv[2] if len(sys.argv) > 2 else None

    try:
        puzzle = load_puzzle(puzzle_file)
    except Exception as e:
        print(f"Error loading puzzle: {e}")
        sys.exit(1)

    print("Loaded puzzle:")
    print(puzzle)

    if not puzzle.is_valid():
        print("The loaded puzzle is invalid.")
        sys.exit(1)

    result: SolverResult = solve_sudoku(puzzle)

    if result.solved:
        print("Puzzle solved successfully:")
        print(result.puzzle)
        if solution_file:
            try:
                save_puzzle(result.puzzle, solution_file)
                print(f"Solution saved to {solution_file}")
            except Exception as e:
                print(f"Error saving solution: {e}")
    else:
        print("Puzzle could not be solved.")
