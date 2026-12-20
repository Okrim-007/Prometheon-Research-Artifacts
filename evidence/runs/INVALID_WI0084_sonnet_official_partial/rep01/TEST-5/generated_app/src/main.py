import time
from src.database import init_database, save_puzzle, save_solution, load_puzzle, load_solution
from src.validator import validate_puzzle_input, validate_solution_completeness
from src.solver import solve_sudoku
from src.display import display_grid
from src.input_handler import read_puzzle_from_terminal

def solve_puzzle_flow():
    print("\n=== Solve New Puzzle ===")
    grid = read_puzzle_from_terminal()
    
    if grid is None or not validate_puzzle_input(grid):
        print("Invalid puzzle input. Please ensure 9x9 grid with digits 0-9.")
        return
    
    print("\nOriginal Puzzle:")
    display_grid(grid)
    
    puzzle_id = save_puzzle(grid)
    print(f"\nPuzzle saved with ID: {puzzle_id}")
    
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
        print("\nSolution saved to database.")
    else:
        print("\nNo solution found or puzzle is unsolvable.")

def load_puzzle_flow():
    print("\n=== Load Existing Puzzle ===")
    try:
        puzzle_id = int(input("Enter puzzle ID: "))
    except ValueError:
        print("Invalid ID.")
        return
    
    grid = load_puzzle(puzzle_id)
    if grid is None:
        print(f"Puzzle ID {puzzle_id} not found.")
        return
    
    print("\nOriginal Puzzle:")
    display_grid(grid)
    
    solution_grid, solve_time_ms = load_solution(puzzle_id)
    if solution_grid:
        print(f"\nSolution (solved in {solve_time_ms:.2f} ms):")
        display_grid(solution_grid)
    else:
        print("\nNo solution found in database for this puzzle.")

def main():
    init_database()
    print("Sudoku Solver CLI")
    print("=================")
    
    while True:
        print("\nMenu:")
        print("1. Solve new puzzle")
        print("2. Load existing puzzle")
        print("3. Exit")
        
        choice = input("\nSelect option: ").strip()
        
        if choice == '1':
            solve_puzzle_flow()
        elif choice == '2':
            load_puzzle_flow()
        elif choice == '3':
            print("Goodbye!")
            break
        else:
            print("Invalid option. Please select 1, 2, or 3.")

if __name__ == "__main__":
    main()
