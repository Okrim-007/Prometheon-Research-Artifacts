import json
import os
from typing import Optional
from src.entities import SudokuPuzzle, SudokuSolution

STORAGE_DIR = os.path.join(os.path.dirname(__file__), '..', 'storage')

if not os.path.exists(STORAGE_DIR):
    os.makedirs(STORAGE_DIR)


def save_puzzle(puzzle: SudokuPuzzle, filename: str) -> None:
    path = os.path.join(STORAGE_DIR, filename)
    with open(path, 'w', encoding='utf-8') as f:
        json.dump(puzzle.to_list(), f)


def load_puzzle(filename: str) -> Optional[SudokuPuzzle]:
    path = os.path.join(STORAGE_DIR, filename)
    if not os.path.exists(path):
        return None
    with open(path, 'r', encoding='utf-8') as f:
        data = json.load(f)
    return SudokuPuzzle.from_list(data)


def save_solution(solution: SudokuSolution, filename: str) -> None:
    path = os.path.join(STORAGE_DIR, filename)
    with open(path, 'w', encoding='utf-8') as f:
        json.dump(solution.to_list(), f)


def load_solution(filename: str) -> Optional[SudokuSolution]:
    path = os.path.join(STORAGE_DIR, filename)
    if not os.path.exists(path):
        return None
    with open(path, 'r', encoding='utf-8') as f:
        data = json.load(f)
    return SudokuSolution.from_list(data)
