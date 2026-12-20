"""Input/output operations for loading puzzles from files or stdin and outputting solutions to stdout."""

import sys
from typing import List, Optional
from src.sudoku_solver import SudokuGrid


def parse_grid_text(text: str) -> Optional[List[List[int]]]:
    """Parse a text representation of a Sudoku grid.
    
    Expected format:
    - 9 lines with 9 digits each
    - Digits 1-9 represent clues, 0 or . represent empty cells
    - Whitespace is ignored
    """
    lines = [line.strip() for line in text.strip().split('\n') if line.strip()]
    
    if len(lines) != 9:
        return None
    
    grid = []
    for line in lines:
        # Remove whitespace
        line = line.replace(' ', '').replace('\t', '')
        
        if len(line) != 9:
            return None
        
        row = []
        for char in line:
            if char == '.':
                row.append(0)
            elif char.isdigit():
                row.append(int(char))
            else:
                return None
        
        grid.append(row)
    
    return grid


def load_puzzle_from_input(filename: Optional[str] = None) -> Optional[List[List[int]]]:
    """Load a Sudoku puzzle from a file or stdin.
    
    Args:
        filename: Path to input file, or None to read from stdin
    
    Returns:
        9x9 grid as list of lists, or None if parsing fails
    """
    try:
        if filename:
            with open(filename, 'r', encoding='utf-8') as f:
                text = f.read()
        else:
            text = sys.stdin.read()
        
        return parse_grid_text(text)
    except (IOError, OSError) as e:
        print(f"Error reading input: {e}", file=sys.stderr)
        return None


def output_solved_grid(grid: List[List[int]]) -> None:
    """Output a solved Sudoku grid to stdout.
    
    Args:
        grid: 9x9 solved grid as list of lists
    """
    for row in grid:
        print(' '.join(str(val) for val in row))
