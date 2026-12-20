def parse_grid_string(grid_str: str) -> list:
    lines = grid_str.strip().split('\n')
    grid = []
    for line in lines:
        row = [int(c) if c.isdigit() else 0 for c in line.replace(' ', '')]
        if len(row) == 9:
            grid.append(row)
    return grid if len(grid) == 9 else None

def grid_to_string(grid: list) -> str:
    result = []
    for i, row in enumerate(grid):
        if i % 3 == 0 and i != 0:
            result.append('------+-------+------')
        row_str = ''
        for j, val in enumerate(row):
            if j % 3 == 0 and j != 0:
                row_str += '| '
            row_str += str(val) + ' '
        result.append(row_str)
    return '\n'.join(result)

def get_box_index(row: int, col: int) -> int:
    return (row // 3) * 3 + (col // 3)

def is_valid_move(grid: list, row: int, col: int, num: int) -> bool:
    for c in range(9):
        if grid[row][c] == num:
            return False
    for r in range(9):
        if grid[r][col] == num:
            return False
    box_row, box_col = 3 * (row // 3), 3 * (col // 3)
    for r in range(box_row, box_row + 3):
        for c in range(box_col, box_col + 3):
            if grid[r][c] == num:
                return False
    return True
