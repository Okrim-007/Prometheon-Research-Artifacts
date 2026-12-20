def read_puzzle_from_terminal():
    """Read a 9x9 Sudoku puzzle from terminal input."""
    print("Enter the Sudoku puzzle row by row.")
    print("Use digits 1-9 for given cells and 0 or . for empty cells.")
    print("You can enter 9 digits per line (no spaces) or space-separated digits.")
    print()
    
    grid = []
    for i in range(9):
        while True:
            line = input(f"Row {i+1}: ").strip()
            row = parse_row_string(line)
            if row is not None and len(row) == 9:
                grid.append(row)
                break
            else:
                print("Invalid input. Please enter exactly 9 digits (0-9).")
    
    return grid

def parse_grid_string(grid_str):
    """Parse a multi-line grid string into a 9x9 list of lists."""
    lines = [line.strip() for line in grid_str.strip().split("\n") if line.strip()]
    grid = []
    
    for line in lines:
        row = parse_row_string(line)
        if row is not None:
            grid.append(row)
    
    if len(grid) == 9 and all(len(row) == 9 for row in grid):
        return grid
    return None

def parse_row_string(row_str):
    """Parse a single row string into a list of 9 integers."""
    row_str = row_str.replace(".", "0").replace(" ", "")
    
    if len(row_str) == 9 and all(c.isdigit() for c in row_str):
        return [int(c) for c in row_str]
    
    # Try space-separated
    parts = row_str.split()
    if len(parts) == 9:
        try:
            row = []
            for p in parts:
                p = p.replace(".", "0")
                if p.isdigit() and 0 <= int(p) <= 9:
                    row.append(int(p))
                else:
                    return None
            return row
        except ValueError:
            return None
    
    return None
