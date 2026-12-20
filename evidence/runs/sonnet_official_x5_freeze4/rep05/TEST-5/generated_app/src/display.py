from typing import List

def format_grid_string(grid: List[List[int]]) -> str:
    """Format grid as a string with visual separators for 3x3 boxes."""
    lines = []
    for i in range(9):
        if i > 0 and i % 3 == 0:
            lines.append("------+-------+------")
        
        row_parts = []
        for j in range(9):
            if j > 0 and j % 3 == 0:
                row_parts.append("| ")
            
            cell = grid[i][j]
            row_parts.append(str(cell) if cell != 0 else ".")
            row_parts.append(" ")
        
        lines.append("".join(row_parts).rstrip())
    
    return "\n".join(lines)

def display_grid(grid: List[List[int]], title: str = ""):
    """Display a Sudoku grid in the terminal."""
    if title:
        print(f"\n{title}")
        print("=" * len(title))
    print(format_grid_string(grid))
    print()
