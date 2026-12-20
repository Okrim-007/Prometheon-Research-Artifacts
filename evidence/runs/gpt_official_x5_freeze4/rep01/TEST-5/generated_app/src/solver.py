from typing import List, Optional
from src.entities import SudokuPuzzle, SudokuSolution


def validate_puzzle(puzzle: SudokuPuzzle) -> bool:
    grid = puzzle.to_list()

    def is_valid_block(block: List[Optional[int]]) -> bool:
        nums = [x for x in block if x is not None]
        return len(nums) == len(set(nums)) and all(1 <= n <= 9 for n in nums)

    # Check rows
    for row in grid:
        if not is_valid_block(row):
            return False

    # Check columns
    for col_idx in range(9):
        col = [grid[row_idx][col_idx] for row_idx in range(9)]
        if not is_valid_block(col):
            return False

    # Check 3x3 blocks
    for block_row in range(3):
        for block_col in range(3):
            block = []
            for r in range(block_row * 3, block_row * 3 + 3):
                for c in range(block_col * 3, block_col * 3 + 3):
                    block.append(grid[r][c])
            if not is_valid_block(block):
                return False

    return True


def solve_puzzle(puzzle: SudokuPuzzle) -> Optional[SudokuSolution]:
    grid = [row[:] for row in puzzle.to_list()]

    def find_empty() -> Optional[tuple[int, int]]:
        for r in range(9):
            for c in range(9):
                if grid[r][c] is None:
                    return (r, c)
        return None

    def is_safe(r: int, c: int, val: int) -> bool:
        # Check row
        if val in grid[r]:
            return False
        # Check column
        for row_idx in range(9):
            if grid[row_idx][c] == val:
                return False
        # Check 3x3 block
        br = (r // 3) * 3
        bc = (c // 3) * 3
        for rr in range(br, br + 3):
            for cc in range(bc, bc + 3):
                if grid[rr][cc] == val:
                    return False
        return True

    def backtrack() -> bool:
        empty = find_empty()
        if not empty:
            return True
        r, c = empty
        for val in range(1, 10):
            if is_safe(r, c, val):
                grid[r][c] = val
                if backtrack():
                    return True
                grid[r][c] = None
        return False

    if not validate_puzzle(puzzle):
        return None

    if backtrack():
        return SudokuSolution(grid)
    else:
        return None
