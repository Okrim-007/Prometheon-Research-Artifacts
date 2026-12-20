import json
from typing import Optional
from src.sudoku_puzzle import SudokuPuzzle


def save_puzzle(puzzle: SudokuPuzzle, filename: str) -> None:
    data = {
        "grid": puzzle.grid,
        "difficulty": puzzle.difficulty
    }
    with open(filename, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2)


def load_puzzle(filename: str) -> SudokuPuzzle:
    with open(filename, 'r', encoding='utf-8') as f:
        data = json.load(f)
    grid = data.get("grid")
    difficulty = data.get("difficulty")
    return SudokuPuzzle(grid, difficulty)
