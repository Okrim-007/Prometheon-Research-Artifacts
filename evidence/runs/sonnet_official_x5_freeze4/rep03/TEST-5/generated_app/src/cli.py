import argparse
import sys
from typing import Optional

from sudoku_solver import solve_puzzle
from io_handler import (
    load_puzzle_from_file,
    load_puzzle_from_string,
    write_solution_to_stdout,
    write_solution_to_file
)


def parse_arguments() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description='Solve Sudoku puzzles using backtracking algorithm',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog='''Examples:
  python src/cli.py -i puzzle.txt
  python src/cli.py --inline "530070000600195000098000060800060003400803001700020006060000280000419005000080079"
  python src/cli.py -i puzzle.txt -o solution.txt
'''
    )
    
    input_group = parser.add_mutually_exclusive_group()
    input_group.add_argument(
        '-i', '--input',
        type=str,
        help='Path to input file containing Sudoku puzzle'
    )
    input_group.add_argument(
        '--inline',
        type=str,
        help='Inline puzzle string (81 digits, 0 or . for empty cells)'
    )
    
    parser.add_argument(
        '-o', '--output',
        type=str,
        help='Path to output file (default: stdout)'
    )
    
    return parser.parse_args()


def main() -> int:
    args = parse_arguments()
    
    if not args.input and not args.inline:
        print("Error: Must provide either input file or --inline puzzle string.", file=sys.stderr)
        print("Use -h or --help for usage information.", file=sys.stderr)
        return 1
    
    try:
        if args.input:
            grid = load_puzzle_from_file(args.input)
        else:
            grid = load_puzzle_from_string(args.inline)
    except FileNotFoundError:
        print(f"Error: Input file '{args.input}' not found.", file=sys.stderr)
        return 1
    except ValueError as e:
        print(f"Error: Invalid puzzle format - {e}", file=sys.stderr)
        return 1
    except Exception as e:
        print(f"Error: Failed to load puzzle - {e}", file=sys.stderr)
        return 1
    
    solution = solve_puzzle(grid)
    
    if solution is None:
        print("Error: No solution exists for the given puzzle.", file=sys.stderr)
        return 1
    
    try:
        if args.output:
            write_solution_to_file(solution, args.output)
            print(f"Solution written to {args.output}")
        else:
            write_solution_to_stdout(solution)
    except Exception as e:
        print(f"Error: Failed to write solution - {e}", file=sys.stderr)
        return 1
    
    return 0


if __name__ == '__main__':
    sys.exit(main())
