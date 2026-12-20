def parse_grid_string(grid_string):
    lines = [line.strip() for line in grid_string.strip().split('\n') if line.strip()]
    grid = []
    for line in lines:
        if line.startswith('-') or line.startswith('+'):
            continue
        row = []
        for char in line:
            if char.isdigit():
                row.append(int(char))
            elif char == '.' or char == '0':
                row.append(0)
        if len(row) == 9:
            grid.append(row)
    return grid if len(grid) == 9 else None

def read_puzzle_from_terminal():
    print("Enter the Sudoku puzzle (9 lines, 9 digits each, use 0 or . for empty cells):")
    lines = []
    for i in range(9):
        line = input(f"Row {i+1}: ").strip()
        lines.append(line)
    grid_string = '\n'.join(lines)
    return parse_grid_string(grid_string)
