from typing import List, Optional

class SudokuGrid:
    def __init__(self, cells: Optional[List[List[int]]] = None):
        if cells is None:
            self.cells = [[0 for _ in range(9)] for _ in range(9)]
        else:
            if len(cells) != 9 or any(len(row) != 9 for row in cells):
                raise ValueError("Cells must be a 9x9 matrix.")
            self.cells = [list(row) for row in cells]

    def get_cell(self, row: int, col: int) -> int:
        return self.cells[row][col]

    def set_cell(self, row: int, col: int, value: int) -> None:
        if not (0 <= value <= 9):
            raise ValueError("Cell value must be between 0 and 9.")
        self.cells[row][col] = value

    @property
    def is_complete(self) -> bool:
        for row in range(9):
            for col in range(9):
                if self.cells[row][col] == 0:
                    return False
        return True

    @property
    def is_valid(self) -> bool:
        # Check rows
        for row in range(9):
            if not self._is_unit_valid(self.cells[row]):
                return False
        # Check columns
        for col in range(9):
            column = [self.cells[row][col] for row in range(9)]
            if not self._is_unit_valid(column):
                return False
        # Check 3x3 blocks
        for block_row in range(3):
            for block_col in range(3):
                block = []
                for r in range(block_row * 3, block_row * 3 + 3):
                    for c in range(block_col * 3, block_col * 3 + 3):
                        block.append(self.cells[r][c])
                if not self._is_unit_valid(block):
                    return False
        return True

    def _is_unit_valid(self, unit: List[int]) -> bool:
        nums = [n for n in unit if n != 0]
        return len(nums) == len(set(nums))

    def __str__(self) -> str:
        lines = []
        for i, row in enumerate(self.cells):
            line = ''
            for j, val in enumerate(row):
                line += str(val) if val != 0 else '.'
                if j in {2, 5}:
                    line += ' | '
                else:
                    line += ' '
            lines.append(line.strip())
            if i in {2, 5}:
                lines.append('-' * 21)
        return '\n'.join(lines)
