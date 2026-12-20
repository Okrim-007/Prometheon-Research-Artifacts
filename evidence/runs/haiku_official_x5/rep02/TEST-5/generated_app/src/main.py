import sys
from src.ui.cli import CLIInterface
from src.solver.engine import SudokuSolver
from src.persistence.db import Database
from src.persistence.schema import init_database

def main():
    init_database()
    db = Database()
    cli = CLIInterface()
    solver = SudokuSolver()
    
    while True:
        print("\n=== Sudoku Solver ===")
        print("1. Solve new puzzle")
        print("2. Load puzzle from history")
        print("3. Exit")
        choice = input("Choose option: ").strip()
        
        if choice == "1":
            grid = cli.get_puzzle_input()
            if grid:
                result = solver.solve(grid)
                if result:
                    cli.show_result(result)
                    save_choice = input("Save puzzle? (y/n): ").strip().lower()
                    if save_choice == 'y':
                        db.save_puzzle(grid, result)
                else:
                    print("No solution found.")
        elif choice == "2":
            history = db.get_history()
            if history:
                for i, puzzle in enumerate(history, 1):
                    print(f"{i}. {puzzle[1]}")
                idx = int(input("Select puzzle: ")) - 1
                if 0 <= idx < len(history):
                    grid = history[idx][2]
                    cli.display_grid(grid)
            else:
                print("No history found.")
        elif choice == "3":
            break
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()
