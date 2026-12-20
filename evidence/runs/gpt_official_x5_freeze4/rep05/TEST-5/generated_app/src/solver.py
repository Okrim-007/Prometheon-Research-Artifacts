from typing import List, Optional, NamedTuple
from src.sudoku_puzzle import SudokuPuzzle

class SolverResult(NamedTuple):
    solution: Optional[SudokuPuzzle]
    steps: List[str]


def solve_puzzle(puzzle: SudokuPuzzle) -> SolverResult:
    grid = [row[:] for row in puzzle.grid]
    steps = []

    def is_valid(r: int, c: int, val: int) -> bool:
        for i in range(9):
            if grid[r][i] == val:
                return False
            if grid[i][c] == val:
                return False
        br, bc = 3 * (r // 3), 3 * (c // 3)
        for i in range(br, br + 3):
            for j in range(bc, bc + 3):
                if grid[i][j] == val:
                    return False
        return True

    def backtrack() -> bool:
        for i in range(9):
            for j in range(9):
                if grid[i][j] is None:
                    for val in range(1, 10):
                        if is_valid(i, j, val):
                            grid[i][j] = val
                            steps.append(f"Set cell ({i},{j}) to {val}")
                            if backtrack():
                                return True
                            steps.append(f"Backtrack on cell ({i},{j}) from {val}")
                            grid[i][j] = None
                    return False
        return True

    if backtrack():
        return SolverResult(SudokuPuzzle(grid), steps)
    else:
        return SolverResult(None, steps)
