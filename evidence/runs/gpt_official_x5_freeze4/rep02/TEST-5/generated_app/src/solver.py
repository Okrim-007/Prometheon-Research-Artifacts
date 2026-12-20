from typing import NamedTuple, Optional
from src.sudoku_puzzle import SudokuPuzzle

class SolverResult(NamedTuple):
    solved: bool
    puzzle: SudokuPuzzle


def solve_sudoku(puzzle: SudokuPuzzle) -> SolverResult:
    """
    Solve the Sudoku puzzle using backtracking.
    Returns SolverResult with solved=True and the solved puzzle if solvable,
    otherwise solved=False and the original puzzle.
    """
    puzzle_copy = puzzle.copy()

    def backtrack() -> bool:
        for r in range(9):
            for c in range(9):
                if puzzle_copy.get(r, c) == 0:
                    for num in range(1, 10):
                        puzzle_copy.set(r, c, num)
                        if puzzle_copy.is_valid():
                            if backtrack():
                                return True
                        puzzle_copy.set(r, c, 0)
                    return False
        return True

    if backtrack():
        return SolverResult(True, puzzle_copy)
    else:
        return SolverResult(False, puzzle)
