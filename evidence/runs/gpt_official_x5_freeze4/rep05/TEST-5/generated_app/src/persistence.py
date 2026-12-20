import json
import os
from typing import Optional
from src.sudoku_puzzle import SudokuPuzzle
from src.solver import SolverResult


def save_puzzle(puzzle: SudokuPuzzle, filename: str) -> None:
    data = {'grid': [[cell if cell is not None else 0 for cell in row] for row in puzzle.grid]}
    with open(filename, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2)


def load_puzzle(filename: str) -> Optional[SudokuPuzzle]:
    if not os.path.exists(filename):
        return None
    with open(filename, 'r', encoding='utf-8') as f:
        data = json.load(f)
    grid = []
    for row in data.get('grid', []):
        grid.append([cell if cell != 0 else None for cell in row])
    from src.sudoku_puzzle import validate_grid
    if not validate_grid(grid):
        return None
    return SudokuPuzzle(grid)


def save_solution(result: SolverResult, filename: str) -> None:
    if result.solution is None:
        raise ValueError("No solution to save.")
    data = {
        'solution': [[cell if cell is not None else 0 for cell in row] for row in result.solution.grid],
        'steps': result.steps
    }
    with open(filename, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2)


def load_solution(filename: str) -> Optional[SolverResult]:
    if not os.path.exists(filename):
        return None
    with open(filename, 'r', encoding='utf-8') as f:
        data = json.load(f)
    grid = []
    for row in data.get('solution', []):
        grid.append([cell if cell != 0 else None for cell in row])
    from src.sudoku_puzzle import SudokuPuzzle
    from src.solver import SolverResult
    solution = SudokuPuzzle(grid)
    steps = data.get('steps', [])
    return SolverResult(solution, steps)
