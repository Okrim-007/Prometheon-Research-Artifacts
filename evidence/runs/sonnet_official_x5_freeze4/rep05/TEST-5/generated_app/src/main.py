import sys
import time
sys.path.insert(0, 'src')

from database import init_database, save_puzzle, save_solution, load_puzzle, load_solution
from validator import validate_puzzle_input, validate_solution_completeness
from solver import solve_sudoku
from display import display_grid
from input_handler import read_puzzle_from_terminal

def solve_puzzle_flow():
    """Workflow for solving a new puzzle."""
    print("\n=== Solve New Sudoku Puzzle ===")
    
    # Get puzzle input
    puzzle_grid = read_puzzle_from_terminal()
    
    # Validate input
    if not validate_puzzle_input(puzzle_grid):
        print("\nError: Invalid puzzle. Please check for duplicate numbers.")
        return
    
    display_grid(puzzle_grid, "Input Puzzle:")
    
    # Save puzzle
    puzzle_id = save_puzzle(puzzle_grid)
    print(f"Puzzle saved with ID: {puzzle_id}")
    
    # Solve puzzle
    print("\nSolving...")
    solution_grid = [row[:] for row in puzzle_grid]  # Deep copy
    
    start_time = time.time()
    solved = solve_sudoku(solution_grid)
    end_time = time.time()
    
    solve_time_ms = int((end_time - start_time) * 1000)
    
    if solved and validate_solution_completeness(solution_grid):
        display_grid(solution_grid, "Solution:")
        print(f"Solved in {solve_time_ms} ms")
        
        # Save solution
        solution_id = save_solution(puzzle_id, solution_grid, solve_time_ms)
        print(f"Solution saved with ID: {solution_id}")
    else:
        print("\nNo solution found for this puzzle.")

def load_puzzle_flow():
    """Workflow for loading and displaying a saved puzzle."""
    print("\n=== Load Saved Puzzle ===")
    
    try:
        puzzle_id = int(input("Enter puzzle ID: "))
    except ValueError:
        print("Invalid ID.")
        return
    
    puzzle_grid = load_puzzle(puzzle_id)
    if puzzle_grid is None:
        print(f"No puzzle found with ID {puzzle_id}")
        return
    
    display_grid(puzzle_grid, f"Puzzle {puzzle_id}:")
    
    solution_grid = load_solution(puzzle_id)
    if solution_grid:
        display_grid(solution_grid, f"Solution for Puzzle {puzzle_id}:")
    else:
        print("No solution saved for this puzzle.")

def main():
    """Main CLI entrypoint."""
    print("\n" + "="*50)
    print("    Sudoku Solver")
    print("="*50)
    
    # Initialize database
    init_database()
    
    while True:
        print("\nOptions:")
        print("  1. Solve new puzzle")
        print("  2. Load saved puzzle")
        print("  3. Exit")
        
        choice = input("\nSelect option (1-3): ").strip()
        
        if choice == "1":
            solve_puzzle_flow()
        elif choice == "2":
            load_puzzle_flow()
        elif choice == "3":
            print("\nGoodbye!")
            break
        else:
            print("Invalid option. Please try again.")

if __name__ == "__main__":
    main()
