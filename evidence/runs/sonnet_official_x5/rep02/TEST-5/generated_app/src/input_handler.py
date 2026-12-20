def read_puzzle_from_terminal():
    """Read 9x9 Sudoku puzzle from terminal input."""
    print("Enter the Sudoku puzzle row by row.")
    print("Use digits 1-9 for filled cells and 0 or . for empty cells.")
    print("You can enter 9 digits per line (with or without spaces).")
    print()
    
    grid = []
    for i in range(9):
        while True:
            line = input(f"Row {i + 1}: ").strip()
            row = parse_row_string(line)
            if row:
                grid.append(row)
                break
            else:
                print("Invalid input. Please enter 9 digits (0-9 or use . for empty).")
    
    return grid

def parse_row_string(line):
    """Parse a single row string into list of integers."""
    # Remove spaces and convert . to 0
    line = line.replace(" ", "").replace(".", "0")
    
    if len(line) != 9:
        return None
    
    row = []
    for char in line:
        if char.isdigit():
            digit = int(char)
            if 0 <= digit <= 9:
                row.append(digit)
            else:
                return None
        else:
            return None
    
    return row

def parse_grid_string(grid_str):
    """Parse multi-line grid string into 9x9 list."""
    lines = [line.strip() for line in grid_str.strip().split("\n") if line.strip()]
    grid = []
    
    for line in lines:
        row = parse_row_string(line)
        if row:
            grid.append(row)
    
    if len(grid) == 9:
        return grid
    return None
