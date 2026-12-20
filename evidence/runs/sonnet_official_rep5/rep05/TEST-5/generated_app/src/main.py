import time
from database import init_database
from models import save_puzzle, get_puzzle, update_puzzle_solved, save_solution, get_solution_by_puzzle_id
from validator import validate_puzzle_input, is_complete_solution
from solver import solve_sudoku
from ui import display_grid, input_puzzle, display_menu, input_puzzle_id

def solve_puzzle_flow():
    print("\n--- Solve New Puzzle ---")
    grid = input_puzzle()
    
    print("\nValidating puzzle...")
    if not validate_puzzle_input(grid):
        print("Error: Invalid puzzle. Please check the input constraints.")
        return
    
    print("Puzzle is valid.")
    print("\nInitial puzzle:")
    display_grid(grid)
    
    puzzle_id = save_puzzle(grid)
    print(f"Puzzle saved with ID: {puzzle_id}")
    
    print("\nSolving...")
    solution_grid = [row[:] for row in grid]
    
    start_time = time.perf_counter()
    solved = solve_sudoku(solution_grid)
    end_time = time.perf_counter()
    
    computation_time_ms = int((end_time - start_time) * 1000)
    
    if solved and is_complete_solution(solution_grid):
        print(f"\nSolved in {computation_time_ms} ms!")
        print("\nSolution:")
        display_grid(solution_grid)
        
        save_solution(puzzle_id, solution_grid, computation_time_ms)
        update_puzzle_solved(puzzle_id)
        print(f"Solution saved for puzzle ID {puzzle_id}.")
    else:
        print("\nNo solution found for this puzzle.")

def load_puzzle_flow():
    print("\n--- Load Saved Puzzle ---")
    puzzle_id = input_puzzle_id()
    
    puzzle = get_puzzle(puzzle_id)
    if not puzzle:
        print(f"\nError: No puzzle found with ID {puzzle_id}.")
        return
    
    print(f"\nPuzzle ID: {puzzle['id']}")
    print(f"Created at: {puzzle['created_at']}")
    print(f"Solved: {'Yes' if puzzle['is_solved'] else 'No'}")
    print("\nInitial puzzle:")
    display_grid(puzzle['initial_state'])
    
    if puzzle['is_solved']:
        solution = get_solution_by_puzzle_id(puzzle_id)
        if solution:
            print(f"\nSolution (computed in {solution['computation_time_ms']} ms):")
            display_grid(solution['solved_state'])
        else:
            print("\nSolution data not found.")
    else:
        print("\nThis puzzle has not been solved yet.")

def main():
    init_database()
    
    while True:
        choice = display_menu()
        
        if choice == "1":
            solve_puzzle_flow()
        elif choice == "2":
            load_puzzle_flow()
        elif choice == "3":
            print("\nExiting. Goodbye!")
            break

if __name__ == "__main__":
    main()
