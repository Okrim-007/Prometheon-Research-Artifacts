from typing import List, Optional

def parse_grid_string(grid_string: str) -> Optional[List[List[int]]]:
    """Parse a grid string into a 9x9 list of lists."""
    # Remove whitespace and split into characters
    chars = [c for c in grid_string if c.isdigit() or c == '.' or c == '0']
    
    if len(chars) != 81:
        return None
    
    grid = []
    for i in range(9):
        row = []
        for j in range(9):
            char = chars[i * 9 + j]
            if char == '.':
                row.append(0)
            else:
                digit = int(char)
                if digit < 0 or digit > 9:
                    return None
                row.append(digit)
        grid.append(row)
    
    return grid

def read_puzzle_from_terminal() -> List[List[int]]:
    """Read a Sudoku puzzle from terminal input."""
    print("\nEnter Sudoku puzzle (81 digits, use 0 or . for empty cells):")
    print("You can enter it as one line or multiple lines.")
    print("Example: 530070000600195000098000060800060003400803001700020006060000280000419005000080079")
    print()
    
    accumulated = ""
    while len([c for c in accumulated if c.isdigit() or c == '.']) < 81:
        line = input("> ").strip()
        accumulated += line
    
    grid = parse_grid_string(accumulated)
    
    if grid is None:
        print("Invalid input. Please try again.")
        return read_puzzle_from_terminal()
    
    return grid
