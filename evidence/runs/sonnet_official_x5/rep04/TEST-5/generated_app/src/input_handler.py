def read_puzzle_from_terminal():
    """Read 9x9 Sudoku puzzle from terminal input."""
    print("Enter Sudoku puzzle (9 lines, 9 digits each, use 0 for empty cells):")
    lines = []
    for i in range(9):
        while True:
            line = input(f"Row {i+1}: ").strip()
            if len(line) == 9 and all(c.isdigit() for c in line):
                lines.append(line)
                break
            else:
                print("Invalid input. Enter exactly 9 digits (0-9).")
    
    return parse_grid_string(lines)

def parse_grid_string(lines):
    """Parse list of 9 strings into 9x9 grid."""
    grid = []
    for line in lines:
        row = [int(c) for c in line]
        grid.append(row)
    return grid
