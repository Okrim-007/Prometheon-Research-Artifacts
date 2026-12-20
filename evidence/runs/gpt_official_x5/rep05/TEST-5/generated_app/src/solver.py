from typing import Optional
from src.entities import SudokuPuzzle, SolverResult

# Deterministic solver using simple elimination and single candidate techniques

def solve_sudoku(puzzle: SudokuPuzzle) -> SolverResult:
    grid = [row[:] for row in puzzle.grid]

    def possible_values(r: int, c: int) -> set[int]:
        if grid[r][c] is not None:
            return set()
        used = set()
        # Row
        used.update(cell for cell in grid[r] if cell is not None)
        # Column
        used.update(grid[i][c] for i in range(9) if grid[i][c] is not None)
        # Box
        br, bc = 3 * (r // 3), 3 * (c // 3)
        for i in range(br, br + 3):
            for j in range(bc, bc + 3):
                if grid[i][j] is not None:
                    used.add(grid[i][j])
        return set(range(1, 10)) - used

    progress = True
    while progress:
        progress = False
        for r in range(9):
            for c in range(9):
                if grid[r][c] is None:
                    candidates = possible_values(r, c)
                    if len(candidates) == 0:
                        return SolverResult(False, None, f"No candidates for cell ({r+1},{c+1}), puzzle unsolvable.")
                    if len(candidates) == 1:
                        grid[r][c] = candidates.pop()
                        progress = True
    solved = all(all(cell is not None for cell in row) for row in grid)
    if solved:
        return SolverResult(True, SudokuPuzzle(grid), "Puzzle solved successfully.")
    else:
        return SolverResult(False, SudokuPuzzle(grid), "Could not solve puzzle deterministically.")
