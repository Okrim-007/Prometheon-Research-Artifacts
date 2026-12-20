"""Command-line interface entry point that orchestrates puzzle loading, solving, and output."""

import sys
from src.sudoku_solver import solve_puzzle
from src.io_handler import load_puzzle_from_input, output_solved_grid


def main() -> int:
    """Main entry point for the Sudoku solver CLI.
    
    Usage:
        python -m src.main [input_file]
    
    If no input_file is provided, reads from stdin.
    Outputs the solved puzzle to stdout, or an error message to stderr.
    
    Returns:
        0 on success, 1 on error
    """
    # Determine input source
    filename = None
    if len(sys.argv) > 1:
        filename = sys.argv[1]
    
    # Load puzzle
    grid = load_puzzle_from_input(filename)
    if grid is None:
        print("Error: Failed to load or parse puzzle", file=sys.stderr)
        return 1
    
    # Solve puzzle
    solution = solve_puzzle(grid)
    if solution is None:
        print("Error: Puzzle is invalid or has no solution", file=sys.stderr)
        return 1
    
    # Output solution
    output_solved_grid(solution)
    return 0


if __name__ == '__main__':
    sys.exit(main())
