def display_grid(grid):
    """Display a Sudoku grid with visual separators for 3x3 boxes."""
    print(format_grid_string(grid))

def format_grid_string(grid):
    """Format a Sudoku grid as a string with box separators."""
    lines = []
    lines.append("+-------+-------+-------+")
    
    for i in range(9):
        row_str = "| "
        for j in range(9):
            cell = grid[i][j]
            row_str += str(cell) if cell != 0 else "."
            row_str += " "
            if (j + 1) % 3 == 0:
                row_str += "| "
        lines.append(row_str.rstrip())
        
        if (i + 1) % 3 == 0:
            lines.append("+-------+-------+-------+")
    
    return "\n".join(lines)
