def display_grid(grid):
    print("\n" + "=" * 37)
    for i in range(9):
        if i % 3 == 0 and i != 0:
            print("  " + "-" * 33)
        
        row_str = "  "
        for j in range(9):
            if j % 3 == 0 and j != 0:
                row_str += "| "
            
            cell = grid[i][j]
            row_str += str(cell) if cell != 0 else "."
            row_str += "  "
        
        print(row_str)
    print("=" * 37 + "\n")

def input_puzzle():
    print("Enter the Sudoku puzzle row by row.")
    print("Use 0 or . for empty cells. Enter 9 digits per row.\n")
    
    grid = []
    for i in range(9):
        while True:
            row_input = input(f"Row {i + 1}: ").strip().replace(".", "0").replace(" ", "")
            
            if len(row_input) != 9:
                print("  Error: Please enter exactly 9 digits.")
                continue
            
            try:
                row = [int(ch) for ch in row_input]
                if all(0 <= num <= 9 for num in row):
                    grid.append(row)
                    break
                else:
                    print("  Error: Digits must be between 0 and 9.")
            except ValueError:
                print("  Error: Please enter only digits.")
    
    return grid

def display_menu():
    print("\n" + "=" * 40)
    print("  Sudoku Solver")
    print("=" * 40)
    print("1. Solve a new puzzle")
    print("2. Load and view a saved puzzle")
    print("3. Exit")
    print("=" * 40)
    
    while True:
        choice = input("Select an option (1-3): ").strip()
        if choice in ["1", "2", "3"]:
            return choice
        print("  Invalid choice. Please enter 1, 2, or 3.")

def input_puzzle_id():
    while True:
        try:
            puzzle_id = int(input("Enter puzzle ID: ").strip())
            if puzzle_id > 0:
                return puzzle_id
            print("  Error: Puzzle ID must be a positive integer.")
        except ValueError:
            print("  Error: Please enter a valid integer.")
