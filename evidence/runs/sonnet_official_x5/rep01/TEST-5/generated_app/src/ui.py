def display_grid(grid):
    """Display a Sudoku grid in a formatted way."""
    print()
    for i, row in enumerate(grid):
        if i % 3 == 0 and i != 0:
            print("------+-------+------")
        row_str = ""
        for j, val in enumerate(row):
            if j % 3 == 0 and j != 0:
                row_str += "| "
            row_str += str(val if val != 0 else ".") + " "
        print(row_str)
    print()

def input_puzzle():
    """Prompt user to input a Sudoku puzzle. Returns a 9x9 grid."""
    print("Enter the Sudoku puzzle row by row.")
    print("Use 0 or . for empty cells. Enter 9 digits per row.")
    print()
    
    grid = []
    for i in range(9):
        while True:
            row_input = input(f"Row {i+1}: ").strip().replace(".", "0").replace(" ", "")
            if len(row_input) == 9 and all(c in "0123456789" for c in row_input):
                grid.append([int(c) for c in row_input])
                break
            else:
                print("Invalid input. Please enter exactly 9 digits (0-9).")
    
    return grid

def display_menu():
    """Display the main menu and return user choice."""
    print("\n=== Sudoku Solver ===")
    print("1. Solve a new puzzle")
    print("2. Load an existing puzzle")
    print("3. Exit")
    
    while True:
        choice = input("\nEnter your choice (1-3): ").strip()
        if choice in ["1", "2", "3"]:
            return choice
        print("Invalid choice. Please enter 1, 2, or 3.")

def input_puzzle_id():
    """Prompt user to input a puzzle ID."""
    while True:
        try:
            puzzle_id = int(input("Enter puzzle ID: ").strip())
            return puzzle_id
        except ValueError:
            print("Invalid input. Please enter a numeric ID.")
