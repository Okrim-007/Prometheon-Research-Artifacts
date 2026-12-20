"""File-based input/output operations for loading puzzles from text files and writing solutions to stdout or files."""

import sys
from typing import List, Optional


def load_puzzle_from_file(filepath: str) -> Optional[List[List[int]]]:
    """Load a Sudoku puzzle from a text file.
    
    Expected format:
    - 9 lines with 9 digits each
    - 0 represents empty cells
    - Digits 1-9 represent filled cells
    - Whitespace and non-digit characters (except newlines) are ignored
    """
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
        return load_puzzle_from_string(content)
    except FileNotFoundError:
        print(f"Error: File '{filepath}' not found.", file=sys.stderr)
        return None
    except IOError as e:
        print(f"Error reading file '{filepath}': {e}", file=sys.stderr)
        return None


def load_puzzle_from_string(content: str) -> Optional[List[List[int]]]:
    """Load a Sudoku puzzle from a string.
    
    Expected format:
    - 9 lines with 9 digits each
    - 0 represents empty cells
    - Digits 1-9 represent filled cells
    - Whitespace and non-digit characters (except newlines) are ignored
    """
    grid = []
    lines = content.strip().split('\n')
    
    for line in lines:
        # Extract only digits from the line
        digits = [c for c in line if c.isdigit()]
        
        if len(digits) == 9:
            row = [int(d) for d in digits]
            grid.append(row)
    
    if len(grid) != 9:
        print(f"Error: Expected 9 rows, found {len(grid)}.", file=sys.stderr)
        return None
    
    for i, row in enumerate(grid):
        if len(row) != 9:
            print(f"Error: Row {i+1} has {len(row)} digits, expected 9.", file=sys.stderr)
            return None
    
    return grid


def write_solution_to_stdout(solution: List[List[int]]) -> None:
    """Write the solution to stdout in a readable format."""
    for i, row in enumerate(solution):
        if i > 0 and i % 3 == 0:
            print("-" * 21)
        
        row_str = ""
        for j, val in enumerate(row):
            if j > 0 and j % 3 == 0:
                row_str += "| "
            row_str += str(val) + " "
        
        print(row_str.rstrip())


def write_solution_to_file(solution: List[List[int]], filepath: str) -> bool:
    """Write the solution to a file.
    
    Returns True on success, False on failure.
    """
    try:
        with open(filepath, 'w', encoding='utf-8') as f:
            for i, row in enumerate(solution):
                if i > 0 and i % 3 == 0:
                    f.write("-" * 21 + "\n")
                
                row_str = ""
                for j, val in enumerate(row):
                    if j > 0 and j % 3 == 0:
                        row_str += "| "
                    row_str += str(val) + " "
                
                f.write(row_str.rstrip() + "\n")
        
        return True
    except IOError as e:
        print(f"Error writing to file '{filepath}': {e}", file=sys.stderr)
        return False
