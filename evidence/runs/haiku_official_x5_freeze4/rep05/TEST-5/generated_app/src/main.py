import sys
from src.ui.cli import CLIInterface
from src.solver.engine import solve
from src.persistence.db import Database

def main():
    print("=" * 40)
    print("Sudoku Solver")
    print("=" * 40)
    
    cli = CLIInterface()
    db = Database()
    
    while True:
        print("\nOptions:")
        print("1. Solve a new puzzle")
        print("2. View puzzle history")
        print("3. Exit")
        
        choice = input("\nSelect option (1-3): ").strip()
        
        if choice == "1":
            grid = cli.get_puzzle_input()
            if grid:
                print("\nOriginal puzzle:")
                cli.display_grid(grid)
                print("Solving...")
                result = solve(grid)
                cli.display_result(result)
                if result.solved:
                    db.save_puzzle(grid, result.grid, "user_input")
        
        elif choice == "2":
            history = db.get_puzzle_history()
            if history:
                print("\nPuzzle History:")
                for puzzle_id, difficulty, timestamp, solved in history:
                    status = "Solved" if solved else "Unsolved"
                    print(f"ID: {puzzle_id}, Difficulty: {difficulty}, Status: {status}, Time: {timestamp}")
            else:
                print("\nNo puzzle history found")
        
        elif choice == "3":
            print("Goodbye!")
            break
        
        else:
            print("Invalid option")

if __name__ == "__main__":
    main()
