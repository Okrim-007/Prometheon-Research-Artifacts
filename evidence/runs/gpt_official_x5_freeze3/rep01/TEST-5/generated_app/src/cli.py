import sys
from src.user_input import UserInput
from src.solver import Solver
from src.solution_output import SolutionOutput


def main() -> None:
    input_lines = []
    if len(sys.argv) > 1:
        # Read from file
        filename = sys.argv[1]
        try:
            with open(filename, 'r', encoding='utf-8') as f:
                input_lines = [line.rstrip('\n') for line in f if line.strip()]
        except Exception as e:
            print(f"Error reading file '{filename}': {e}")
            sys.exit(1)
    else:
        print(f"Enter Sudoku puzzle, {9} lines with 9 characters each (digits 1-9 or '.' for empty):")
        for _ in range(9):
            line = input().strip()
            input_lines.append(line)

    try:
        sudoku_grid = UserInput.parse_input(input_lines)
    except ValueError as e:
        print(f"Invalid input: {e}")
        sys.exit(1)

    solver = Solver(sudoku_grid)
    solved_grid = solver.solve()

    if solved_grid is not None:
        output = SolutionOutput(solved_grid, True)
    else:
        output = SolutionOutput(None, False, "Puzzle cannot be solved.")

    print(output)

if __name__ == '__main__':
    main()
