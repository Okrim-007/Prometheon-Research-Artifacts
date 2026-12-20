import time
import sys
from database import init_database
from models import save_puzzle, get_puzzle, update_puzzle_solved, save_solution, get_solution_by_puzzle_id
from validator import validate_grid, is_complete
from solver import solve_sudoku
from ui import display_grid, input_puzzle, display_menu, input_puzzle_id

def solve_new_puzzle():
    """Handle the flow for solving a new puzzle."""
    print("\n--- Solve New Puzzle ---")
    grid = input_puzzle()
    
    print("\nOriginal puzzle:")
    display_grid(grid)
    
    if not validate_grid(grid):
        print("Error: The puzzle contains invalid constraints.")
        return
    
    puzzle_id = save_puzzle(grid)
    print(f"Puzzle saved with ID: {puzzle_id}")
    
    solution_grid = [row[:] for row in grid]
    
    print("\nSolving...")
    start_time = time.time()
    solved = solve_sudoku(solution_grid)
    end_time = time.time()
    
    computation_time_ms = (end_time - start_time) * 1000
    
    if solved and is_complete(solution_grid):
        print(f"\nSolution found in {computation_time_ms:.2f} ms!")
        display_grid(solution_grid)
        
        save_solution(puzzle_id, solution_grid, computation_time_ms)
        update_puzzle_solved(puzzle_id)
        print(f"Solution saved for puzzle ID: {puzzle_id}")
    else:
        print("\nNo solution exists for this puzzle.")

def load_existing_puzzle():
    """Handle the flow for loading an existing puzzle."""
    print("\n--- Load Existing Puzzle ---")
    puzzle_id = input_puzzle_id()
    
    puzzle_data = get_puzzle(puzzle_id)
    if not puzzle_data:
        print(f"Error: No puzzle found with ID {puzzle_id}.")
        return
    
    pid, grid, created_at, is_solved = puzzle_data
    
    print(f"\nPuzzle ID: {pid}")
    print(f"Created at: {created_at}")
    print(f"Status: {'Solved' if is_solved else 'Unsolved'}")
    print("\nPuzzle:")
    display_grid(grid)
    
    if is_solved:
        solution_data = get_solution_by_puzzle_id(puzzle_id)
        if solution_data:
            sid, solution_grid, computation_time_ms, solved_at = solution_data
            print(f"\nSolution (computed in {computation_time_ms:.2f} ms):")
            display_grid(solution_grid)
            print(f"Solved at: {solved_at}")
    else:
        print("\nThis puzzle has not been solved yet.")

def main():
    """Main application entry point."""
    init_database()
    
    while True:
        choice = display_menu()
        
        if choice == "1":
            solve_new_puzzle()
        elif choice == "2":
            load_existing_puzzle()
        elif choice == "3":
            print("\nExiting. Goodbye!")
            sys.exit(0)

if __name__ == "__main__":
    main()
