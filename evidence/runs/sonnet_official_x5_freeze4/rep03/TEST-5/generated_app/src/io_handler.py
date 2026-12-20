import sys
from typing import List, Optional


def load_puzzle_from_file(filepath: str) -> List[List[int]]:
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    return load_puzzle_from_string(content)


def load_puzzle_from_string(puzzle_str: str) -> List[List[int]]:
    lines = [line.strip() for line in puzzle_str.strip().split('\n') if line.strip()]
    
    grid = []
    for line in lines:
        row = []
        for char in line:
            if char.isdigit():
                row.append(int(char))
            elif char in '.0_':
                row.append(0)
        if row:
            grid.append(row)
    
    if len(grid) != 9:
        raise ValueError(f"Expected 9 rows, got {len(grid)}")
    for i, row in enumerate(grid):
        if len(row) != 9:
            raise ValueError(f"Row {i} has {len(row)} cells, expected 9")
    
    return grid


def write_solution_to_stdout(solution: List[List[int]]) -> None:
    for row in solution:
        print(' '.join(str(cell) for cell in row))


def write_solution_to_file(solution: List[List[int]], filepath: str) -> None:
    with open(filepath, 'w', encoding='utf-8') as f:
        for row in solution:
            f.write(' '.join(str(cell) for cell in row) + '\n')
