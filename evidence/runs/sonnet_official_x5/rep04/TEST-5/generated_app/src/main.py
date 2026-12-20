import time
from src.database import init_database, save_puzzle, save_solution, load_puzzle, load_solution
from src.validator import validate_puzzle_input, validate_solution_completeness
from src.solver import solve_sudoku
from src.display import display_grid
from src.input_handler import read_puzzle_from_terminal

def main():
    """CLI entrypoint for Sudoku solver application."""
    init_database()
    
    while True:
        print("\n=== Sudoku Solver ===")
        print("1. Solve new puzzle")
        print("2. Load existing puzzle")
        print("3. Exit")
        
        choice = input("Choose option: ").strip()
        
        if choice == "1":
            solve_new_puzzle()
        elif choice == "2":
            load_existing_puzzle()
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter 1, 2, or 3.")

def solve_new_puzzle():
    """Handle workflow for solving a new puzzle."""
    grid = read_puzzle_from_terminal()
    
    valid, message = validate_puzzle_input(grid)
    if not valid:
        print(f"Invalid puzzle: {message}")
        return
    
    print("\nOriginal puzzle:")
    display_grid(grid)
    
    # Save original puzzle
    puzzle_id = save_puzzle(grid)
    print(f"\nPuzzle saved with ID: {puzzle_id}")
    
    # Make a copy for solving
    solution_grid = [row[:] for row in grid]
    
    print("\nSolving...")
    start_time = time.time()
    solved = solve_sudoku(solution_grid)
    end_time = time.time()
    solve_time_ms = (end_time - start_time) * 1000
    
    if solved and validate_solution_completeness(solution_grid):
        print(f"\nSolved in {solve_time_ms:.2f} ms")
        print("\nSolution:")
        display_grid(solution_grid)
        
        # Save solution
        save_solution(puzzle_id, solution_grid, solve_time_ms)
        print("Solution saved to database.")
    else:
        print("\nNo solution found for this puzzle.")

def load_existing_puzzle():
    """Handle workflow for loading an existing puzzle."""
    puzzle_id_str = input("Enter puzzle ID: ").strip()
    
    try:
        puzzle_id = int(puzzle_id_str)
    except ValueError:
        print("Invalid ID. Must be an integer.")
        return
    
    grid = load_puzzle(puzzle_id)
    if grid is None:
        print(f"No puzzle found with ID {puzzle_id}")
        return
    
    print(f"\nPuzzle {puzzle_id}:")
    display_grid(grid)
    
    solution_grid, solve_time_ms = load_solution(puzzle_id)
    if solution_grid is not None:
        print(f"\nSolution (solved in {solve_time_ms:.2f} ms):")
        display_grid(solution_grid)
    else:
        print("\nNo solution found in database for this puzzle.")
        
        solve_choice = input("\nSolve now? (y/n): ").strip().lower()
        if solve_choice == "y":
            solution_grid = [row[:] for row in grid]
            
            print("\nSolving...")
            start_time = time.time()
            solved = solve_sudoku(solution_grid)
            end_time = time.time()
            solve_time_ms = (end_time - start_time) * 1000
            
            if solved and validate_solution_completeness(solution_grid):
                print(f"\nSolved in {solve_time_ms:.2f} ms")
                print("\nSolution:")
                display_grid(solution_grid)
                
                save_solution(puzzle_id, solution_grid, solve_time_ms)
                print("Solution saved to database.")
            else:
                print("\nNo solution found for this puzzle.")

if __name__ == "__main__":
    main()
