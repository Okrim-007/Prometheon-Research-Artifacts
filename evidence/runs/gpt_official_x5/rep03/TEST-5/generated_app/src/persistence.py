import json
from typing import Optional
from src.sudoku_puzzle import SudokuPuzzle
from src.sudoku_solution import SudokuSolution


def save_puzzle(puzzle: SudokuPuzzle, filename: str) -> None:
    with open(filename, 'w', encoding='utf-8') as f:
        json.dump(puzzle.grid, f)


def load_puzzle(filename: str) -> SudokuPuzzle:
    with open(filename, 'r', encoding='utf-8') as f:
        grid = json.load(f)
    return SudokuPuzzle(grid)


def save_solution(solution: SudokuSolution, filename: str) -> None:
    with open(filename, 'w', encoding='utf-8') as f:
        json.dump(solution.grid, f)


def load_solution(filename: str) -> SudokuSolution:
    with open(filename, 'r', encoding='utf-8') as f:
        grid = json.load(f)
    return SudokuSolution(grid)
