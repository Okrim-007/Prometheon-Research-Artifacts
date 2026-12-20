"""Command-line interface entry point that parses arguments, coordinates IO and solver modules, and handles error reporting."""

import sys
import argparse
from pathlib import Path

from sudoku_solver import solve_puzzle, validate_grid
from io_handler import load_puzzle_from_file, write_solution_to_stdout, write_solution_to_file


def parse_arguments() -> argparse.Namespace:
    """Parse command-line arguments."""
    parser = argparse.ArgumentParser(
        description="Solve Sudoku puzzles from text files.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""Input file format:
  - 9 lines with 9 digits each
  - 0 represents empty cells
  - Digits 1-9 represent filled cells
  - Whitespace is ignored

Example:
  530070000
  600195000
  098000060
  800060003
  400803001
  700020006
  060000280
  000419005
  000080079
"""
    )
    
    parser.add_argument(
        'input_file',
        type=str,
        help='Path to the input Sudoku puzzle file'
    )
    
    parser.add_argument(
        '-o', '--output',
        type=str,
        default=None,
        help='Path to the output file (default: print to stdout)'
    )
    
    parser.add_argument(
        '-v', '--validate',
        action='store_true',
        help='Only validate the puzzle without solving'
    )
    
    return parser.parse_args()


def main() -> int:
    """Main entry point for the Sudoku solver CLI."""
    args = parse_arguments()
    
    # Load the puzzle
    grid = load_puzzle_from_file(args.input_file)
    if grid is None:
        return 1
    
    # Validate the puzzle
    if not validate_grid(grid):
        print("Error: Invalid Sudoku puzzle. Check for duplicate numbers in rows, columns, or boxes.", file=sys.stderr)
        return 1
    
    if args.validate:
        print("Puzzle is valid.")
        return 0
    
    # Solve the puzzle
    print("Solving puzzle...")
    solution = solve_puzzle(grid)
    
    if solution is None:
        print("Error: Puzzle has no solution.", file=sys.stderr)
        return 1
    
    print("Solution found!\n")
    
    # Output the solution
    if args.output:
        if write_solution_to_file(solution, args.output):
            print(f"Solution written to '{args.output}'")
            return 0
        else:
            return 1
    else:
        write_solution_to_stdout(solution)
        return 0


if __name__ == '__main__':
    sys.exit(main())
