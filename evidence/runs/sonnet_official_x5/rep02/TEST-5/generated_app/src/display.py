def display_grid(grid):
    """Display Sudoku grid in terminal with visual separators for 3x3 boxes."""
    print(format_grid_string(grid))

def format_grid_string(grid):
    """Format grid as string with box separators."""
    lines = []
    lines.append("+-------+-------+-------+")
    
    for i, row in enumerate(grid):
        row_str = "| "
        for j, cell in enumerate(row):
            if cell == 0:
                row_str += ". "
            else:
                row_str += str(cell) + " "
            
            if (j + 1) % 3 == 0:
                row_str += "| "
        
        lines.append(row_str)
        
        if (i + 1) % 3 == 0:
            lines.append("+-------+-------+-------+")
    
    return "\n".join(lines)
