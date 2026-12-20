import time
import sys
from src.database import init_database, save_puzzle, save_solution, load_puzzle, load_solution
from src.validator import validate_puzzle_input, validate_solution_completeness
from src.solver import solve_sudoku
from src.display import display_grid
from src.input_handler import read_puzzle_from_terminal

def main():
    """Main CLI entrypoint for Sudoku solver application."""
    init_database()
    
    while True:
        print("\n=== Sudoku Solver ===")
        print("1. Solve new puzzle")
        print("2. Load existing puzzle")
        print("3. Exit")
        
        choice = input("\nSelect option: ").strip()
        
        if choice == "1":
            solve_new_puzzle()
        elif choice == "2":
            load_existing_puzzle()
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid option. Please select 1, 2, or 3.")

def solve_new_puzzle():
    """Handle workflow for solving a new puzzle."""
    print("\n--- Enter New Puzzle ---")
    grid = read_puzzle_from_terminal()
    
    if not validate_puzzle_input(grid):
        print("\nError: Invalid puzzle input. Please check constraints.")
        return
    
    print("\nOriginal puzzle:")
    display_grid(grid)
    
    # Save puzzle
    puzzle_id = save_puzzle(grid)
    print(f"\nPuzzle saved with ID: {puzzle_id}")
    
    # Solve
    print("\nSolving...")
    solution_grid = [row[:] for row in grid]  # Deep copy
    
    start_time = time.perf_counter()
    solved = solve_sudoku(solution_grid)
    end_time = time.perf_counter()
    
    solve_time_ms = (end_time - start_time) * 1000
    
    if solved and validate_solution_completeness(solution_grid):
        print(f"\nSolved in {solve_time_ms:.2f} ms")
        print("\nSolution:")
        display_grid(solution_grid)
        
        save_solution(puzzle_id, solution_grid, solve_time_ms)
        print("\nSolution saved to database.")
    else:
        print("\nNo solution found for this puzzle.")

def load_existing_puzzle():
    """Handle workflow for loading and displaying an existing puzzle."""
    puzzle_id_str = input("\nEnter puzzle ID: ").strip()
    
    try:
        puzzle_id = int(puzzle_id_str)
    except ValueError:
        print("Invalid ID. Please enter a number.")
        return
    
    grid = load_puzzle(puzzle_id)
    if grid is None:
        print(f"\nNo puzzle found with ID {puzzle_id}.")
        return
    
    print(f"\nPuzzle {puzzle_id}:")
    display_grid(grid)
    
    solution_grid, solve_time_ms = load_solution(puzzle_id)
    if solution_grid is not None:
        print(f"\nSolution (solved in {solve_time_ms:.2f} ms):")
        display_grid(solution_grid)
    else:
        print("\nNo solution saved for this puzzle.")

if __name__ == "__main__":
    main()
