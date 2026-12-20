import json
import os
from typing import Optional
from src.entities import SudokuPuzzle

SAVE_DIR = os.path.join(os.getcwd(), "saves")

if not os.path.exists(SAVE_DIR):
    os.makedirs(SAVE_DIR)


def save_puzzle(puzzle: SudokuPuzzle, filename: str) -> None:
    path = os.path.join(SAVE_DIR, filename)
    data = {
        "grid": [[cell if cell is not None else 0 for cell in row] for row in puzzle.grid]
    }
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)


def load_puzzle(filename: str) -> Optional[SudokuPuzzle]:
    path = os.path.join(SAVE_DIR, filename)
    if not os.path.exists(path):
        return None
    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)
    grid_raw = data.get("grid")
    if not grid_raw or len(grid_raw) != 9 or any(len(row) != 9 for row in grid_raw):
        return None
    grid = [[cell if cell != 0 else None for cell in row] for row in grid_raw]
    try:
        return SudokuPuzzle(grid)
    except ValueError:
        return None
