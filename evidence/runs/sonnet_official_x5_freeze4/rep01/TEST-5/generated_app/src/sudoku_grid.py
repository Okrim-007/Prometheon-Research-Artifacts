class SudokuGrid:
    def __init__(self):
        self.grid = [[0 for _ in range(9)] for _ in range(9)]
    
    def set_cell(self, row, col, value):
        if 0 <= row < 9 and 0 <= col < 9 and 0 <= value <= 9:
            self.grid[row][col] = value
            return True
        return False
    
    def get_cell(self, row, col):
        if 0 <= row < 9 and 0 <= col < 9:
            return self.grid[row][col]
        return None
    
    def get_row(self, row):
        if 0 <= row < 9:
            return self.grid[row][:]
        return None
    
    def get_column(self, col):
        if 0 <= col < 9:
            return [self.grid[row][col] for row in range(9)]
        return None
    
    def get_box(self, box_row, box_col):
        if 0 <= box_row < 3 and 0 <= box_col < 3:
            values = []
            start_row = box_row * 3
            start_col = box_col * 3
            for r in range(start_row, start_row + 3):
                for c in range(start_col, start_col + 3):
                    values.append(self.grid[r][c])
            return values
        return None
    
    def get_box_for_cell(self, row, col):
        if 0 <= row < 9 and 0 <= col < 9:
            box_row = row // 3
            box_col = col // 3
            return self.get_box(box_row, box_col)
        return None
    
    def is_empty(self, row, col):
        return self.get_cell(row, col) == 0
    
    def find_empty_cell(self):
        for row in range(9):
            for col in range(9):
                if self.grid[row][col] == 0:
                    return (row, col)
        return None
    
    def copy(self):
        new_grid = SudokuGrid()
        for row in range(9):
            for col in range(9):
                new_grid.grid[row][col] = self.grid[row][col]
        return new_grid