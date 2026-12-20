from typing import List, Tuple
from src.sudoku_puzzle import SudokuPuzzle
from src.solver_result import SolverResult


def solve_sudoku(puzzle: SudokuPuzzle) -> SolverResult:
    steps = []
    grid = [row[:] for row in puzzle.grid]

    def find_empty() -> Tuple[int, int] | None:
        for r in range(9):
            for c in range(9):
                if grid[r][c] == 0:
                    return (r, c)
        return None

    def is_valid(r: int, c: int, val: int) -> bool:
        # Check row
        if any(grid[r][x] == val for x in range(9)):
            return False
        # Check column
        if any(grid[x][c] == val for x in range(9)):
            return False
        # Check box
        box_r = (r // 3) * 3
        box_c = (c // 3) * 3
        for i in range(box_r, box_r + 3):
            for j in range(box_c, box_c + 3):
                if grid[i][j] == val:
                    return False
        return True

    def backtrack() -> bool:
        empty = find_empty()
        if not empty:
            return True
        r, c = empty
        for val in range(1, 10):
            if is_valid(r, c, val):
                grid[r][c] = val
                steps.append(f"Set cell ({r},{c}) to {val}")
                if backtrack():
                    return True
                grid[r][c] = 0
                steps.append(f"Backtrack on cell ({r},{c})")
        return False

    solved = backtrack()
    return SolverResult(solved=solved, steps=steps, solution=grid if solved else puzzle.grid)
