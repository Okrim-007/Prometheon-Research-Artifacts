import time
import copy
from src.database import init_database, save_puzzle, save_solution, load_puzzle, load_solution
from src.validator import validate_puzzle_input, validate_solution_completeness
from src.solver import solve_sudoku
from src.display import display_grid
from src.input_handler import read_puzzle_from_terminal

def main():
    """CLI entrypoint for Sudoku solver application."""
    init_database()
    
    print("="*50)
    print("Sudoku Solver")
    print("="*50)
    print()
    
    while True:
        print("\nMenu:")
        print("1. Solve new puzzle")
        print("2. Load existing puzzle")
        print("3. Exit")
        
        choice = input("\nEnter choice (1-3): ").strip()
        
        if choice == "1":
            solve_new_puzzle()
        elif choice == "2":
            load_existing_puzzle()
        elif choice == "3":
            print("\nGoodbye!")
            break
        else:
            print("Invalid choice. Please enter 1, 2, or 3.")

def solve_new_puzzle():
    """Handle workflow for solving a new puzzle."""
    print("\n" + "="*50)
    print("Solve New Puzzle")
    print("="*50 + "\n")
    
    grid = read_puzzle_from_terminal()
    
    if not validate_puzzle_input(grid):
        print("\nError: Invalid puzzle input.")
        return
    
    print("\nOriginal Puzzle:")
    display_grid(grid)
    
    # Save original puzzle
    puzzle_id = save_puzzle(grid)
    print(f"\nPuzzle saved with ID: {puzzle_id}")
    
    # Solve puzzle
    solution_grid = copy.deepcopy(grid)
    start_time = time.perf_counter()
    solved = solve_sudoku(solution_grid)
    end_time = time.perf_counter()
    solve_time_ms = (end_time - start_time) * 1000
    
    if solved and validate_solution_completeness(solution_grid):
        print("\nSolution:")
        display_grid(solution_grid)
        print(f"\nSolved in {solve_time_ms:.2f} milliseconds")
        
        # Save solution
        save_solution(puzzle_id, solution_grid, solve_time_ms)
        print("Solution saved to database.")
    else:
        print("\nNo solution found for this puzzle.")

def load_existing_puzzle():
    """Handle workflow for loading an existing puzzle."""
    print("\n" + "="*50)
    print("Load Existing Puzzle")
    print("="*50 + "\n")
    
    puzzle_id_str = input("Enter puzzle ID: ").strip()
    
    try:
        puzzle_id = int(puzzle_id_str)
    except ValueError:
        print("Invalid ID. Please enter a number.")
        return
    
    grid = load_puzzle(puzzle_id)
    if not grid:
        print(f"\nNo puzzle found with ID {puzzle_id}.")
        return
    
    print("\nOriginal Puzzle:")
    display_grid(grid)
    
    solution_grid, solve_time_ms = load_solution(puzzle_id)
    if solution_grid:
        print("\nSaved Solution:")
        display_grid(solution_grid)
        print(f"\nSolve time: {solve_time_ms:.2f} milliseconds")
    else:
        print("\nNo solution found in database for this puzzle.")
        print("Would you like to solve it now? (y/n): ", end="")
        if input().strip().lower() == 'y':
            solution_grid = copy.deepcopy(grid)
            start_time = time.perf_counter()
            solved = solve_sudoku(solution_grid)
            end_time = time.perf_counter()
            solve_time_ms = (end_time - start_time) * 1000
            
            if solved:
                print("\nSolution:")
                display_grid(solution_grid)
                print(f"\nSolved in {solve_time_ms:.2f} milliseconds")
                save_solution(puzzle_id, solution_grid, solve_time_ms)
                print("Solution saved to database.")
            else:
                print("\nNo solution found for this puzzle.")

if __name__ == "__main__":
    main()
