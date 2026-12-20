from src.solver.validator import validate_grid

class CLIInterface:
    def __init__(self):
        pass
    
    def get_puzzle_input(self):
        print("\nEnter 9x9 Sudoku puzzle (0 for empty cells):")
        print("Enter 9 rows, each with 9 digits separated by spaces")
        grid = []
        for i in range(9):
            while True:
                try:
                    row = list(map(int, input(f"Row {i+1}: ").split()))
                    if len(row) != 9 or not all(0 <= x <= 9 for x in row):
                        print("Invalid input. Enter 9 digits (0-9).")
                        continue
                    grid.append(row)
                    break
                except ValueError:
                    print("Invalid input. Enter 9 digits separated by spaces.")
        
        if validate_grid(grid):
            return grid
        else:
            print("Invalid puzzle state.")
            return None
    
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
    
    def show_result(self, result):
        print("\nSolution found!")
        self.display_grid(result['grid'])
        print(f"Time taken: {result['time']:.3f} seconds")

def display_grid(grid):
    cli = CLIInterface()
    cli.display_grid(grid)

def get_puzzle_input():
    cli = CLIInterface()
    return cli.get_puzzle_input()

def show_result(result):
    cli = CLIInterface()
    cli.show_result(result)
