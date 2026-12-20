from src.sudoku_grid import SudokuGrid

class OutputFormatter:
    @staticmethod
    def format_grid(grid):
        lines = []
        for row in range(9):
            if row > 0 and row % 3 == 0:
                lines.append("------+-------+------")
            
            row_str = ""
            for col in range(9):
                if col > 0 and col % 3 == 0:
                    row_str += "| "
                
                value = grid.get_cell(row, col)
                if value == 0:
                    row_str += ". "
                else:
                    row_str += f"{value} "
            
            lines.append(row_str.rstrip())
        
        return "\n".join(lines)
    
    @staticmethod
    def print_grid(grid):
        print(OutputFormatter.format_grid(grid))