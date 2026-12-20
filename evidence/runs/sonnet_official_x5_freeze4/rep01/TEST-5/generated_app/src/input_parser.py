import sys
from src.sudoku_grid import SudokuGrid

class InputParser:
    @staticmethod
    def parse_from_file(filepath):
        try:
            with open(filepath, 'r') as f:
                lines = f.readlines()
            return InputParser._parse_lines(lines)
        except FileNotFoundError:
            raise ValueError(f"File not found: {filepath}")
        except Exception as e:
            raise ValueError(f"Error reading file: {e}")
    
    @staticmethod
    def parse_from_stdin():
        lines = sys.stdin.readlines()
        return InputParser._parse_lines(lines)
    
    @staticmethod
    def _parse_lines(lines):
        grid = SudokuGrid()
        row_idx = 0
        
        for line in lines:
            line = line.strip()
            if not line or line.startswith('#'):
                continue
            
            values = []
            for char in line:
                if char.isdigit():
                    values.append(int(char))
                elif char in ['.', '0', '_']:
                    values.append(0)
            
            if len(values) == 9:
                for col_idx, value in enumerate(values):
                    if not (0 <= value <= 9):
                        raise ValueError(f"Invalid value {value} at row {row_idx}, col {col_idx}")
                    grid.set_cell(row_idx, col_idx, value)
                row_idx += 1
                
                if row_idx == 9:
                    break
        
        if row_idx != 9:
            raise ValueError(f"Expected 9 rows, got {row_idx}")
        
        return grid
    
    @staticmethod
    def parse(source=None):
        if source is None:
            return InputParser.parse_from_stdin()
        else:
            return InputParser.parse_from_file(source)