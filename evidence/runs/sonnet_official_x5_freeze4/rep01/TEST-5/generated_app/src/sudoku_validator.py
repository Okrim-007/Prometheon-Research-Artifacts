from src.sudoku_grid import SudokuGrid

class SudokuValidator:
    @staticmethod
    def is_valid_unit(values):
        non_zero = [v for v in values if v != 0]
        return len(non_zero) == len(set(non_zero))
    
    @staticmethod
    def is_valid_placement(grid, row, col, value):
        if value == 0:
            return True
        
        original = grid.get_cell(row, col)
        grid.set_cell(row, col, value)
        
        row_values = grid.get_row(row)
        if not SudokuValidator.is_valid_unit(row_values):
            grid.set_cell(row, col, original)
            return False
        
        col_values = grid.get_column(col)
        if not SudokuValidator.is_valid_unit(col_values):
            grid.set_cell(row, col, original)
            return False
        
        box_values = grid.get_box_for_cell(row, col)
        if not SudokuValidator.is_valid_unit(box_values):
            grid.set_cell(row, col, original)
            return False
        
        grid.set_cell(row, col, original)
        return True
    
    @staticmethod
    def is_valid_grid(grid):
        for row in range(9):
            if not SudokuValidator.is_valid_unit(grid.get_row(row)):
                return False
        
        for col in range(9):
            if not SudokuValidator.is_valid_unit(grid.get_column(col)):
                return False
        
        for box_row in range(3):
            for box_col in range(3):
                if not SudokuValidator.is_valid_unit(grid.get_box(box_row, box_col)):
                    return False
        
        return True
    
    @staticmethod
    def is_complete(grid):
        for row in range(9):
            for col in range(9):
                if grid.get_cell(row, col) == 0:
                    return False
        return True
    
    @staticmethod
    def is_solved(grid):
        return SudokuValidator.is_complete(grid) and SudokuValidator.is_valid_grid(grid)