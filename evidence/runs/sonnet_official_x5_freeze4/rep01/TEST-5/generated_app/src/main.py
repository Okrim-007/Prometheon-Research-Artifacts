import sys
from src.input_parser import InputParser
from src.sudoku_solver import SudokuSolver
from src.sudoku_validator import SudokuValidator
from src.output_formatter import OutputFormatter

def main():
    try:
        if len(sys.argv) > 1:
            input_source = sys.argv[1]
        else:
            input_source = None
        
        grid = InputParser.parse(input_source)
        
        if not SudokuValidator.is_valid_grid(grid):
            print("Error: Invalid input puzzle (constraint violation)", file=sys.stderr)
            return 1
        
        print("Input puzzle:")
        OutputFormatter.print_grid(grid)
        print()
        
        solved_grid = SudokuSolver.solve_puzzle(grid)
        
        if solved_grid is None:
            print("Error: Puzzle has no solution", file=sys.stderr)
            return 1
        
        if not SudokuValidator.is_solved(solved_grid):
            print("Error: Solution validation failed", file=sys.stderr)
            return 1
        
        print("Solved puzzle:")
        OutputFormatter.print_grid(solved_grid)
        
        return 0
    
    except ValueError as e:
        print(f"Error: {e}", file=sys.stderr)
        return 1
    except Exception as e:
        print(f"Unexpected error: {e}", file=sys.stderr)
        return 1

if __name__ == "__main__":
    sys.exit(main())