from typing import NamedTuple, Optional
from src.sudoku_puzzle import SudokuPuzzle

class SolverResult(NamedTuple):
    solved: bool
    solution: Optional[SudokuPuzzle]
    steps: int


def solve_sudoku(puzzle: SudokuPuzzle) -> SolverResult:
    """Solve the Sudoku puzzle using backtracking.
    Returns SolverResult with solved status, solution puzzle, and steps count."""
    puzzle_copy = puzzle.copy()
    steps = 0

    def backtrack() -> bool:
        nonlocal steps
        for r in range(9):
            for c in range(9):
                if puzzle_copy.get(r, c) == 0:
                    for num in range(1, 10):
                        puzzle_copy.set(r, c, num)
                        if puzzle_copy.is_valid():
                            steps += 1
                            if backtrack():
                                return True
                        puzzle_copy.set(r, c, 0)
                    return False
        return True

    solved = backtrack()
    if solved:
        return SolverResult(True, puzzle_copy, steps)
    else:
        return SolverResult(False, None, steps)
