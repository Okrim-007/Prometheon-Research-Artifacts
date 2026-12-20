from src.solver.validator import validate_grid, check_conflicts
from src.persistence.db import Database
from src.models import Puzzle

class CLIInterface:
    def __init__(self):
        self.db = Database()
    
    def display_grid(self, grid):
        print("\n")
        for i in range(9):
            if i % 3 == 0 and i != 0:
                print("-" * 25)
            row_str = ""
            for j in range(9):
                if j % 3 == 0 and j != 0:
                    row_str += "| "
                row_str += str(grid[i][j]) + " "
            print(row_str)
        print()
    
    def get_puzzle_input(self):
        print("Enter Sudoku puzzle (9 rows, 9 columns, 0 for empty cells):")
        grid = []
        for i in range(9):
            while True:
                try:
                    row_input = input(f"Row {i+1}: ").strip()
                    if len(row_input) != 9:
                        print("Please enter exactly 9 digits")
                        continue
                    row = [int(c) for c in row_input]
                    if all(0 <= x <= 9 for x in row):
                        grid.append(row)
                        break
                    else:
                        print("Please enter digits 0-9 only")
                except ValueError:
                    print("Please enter digits only")
        if validate_grid(grid):
            return grid
        else:
            print("Invalid grid")
            return None
    
    def display_result(self, result):
        if result.solved:
            print("\nSolution found in", result.steps, "steps:")
            self.display_grid(result.grid)
        else:
            print("\nNo solution found:", result.error)
            self.display_grid(result.grid)

def display_grid(grid):
    cli = CLIInterface()
    cli.display_grid(grid)

def get_puzzle_input():
    cli = CLIInterface()
    return cli.get_puzzle_input()

def display_result(result):
    cli = CLIInterface()
    cli.display_result(result)
