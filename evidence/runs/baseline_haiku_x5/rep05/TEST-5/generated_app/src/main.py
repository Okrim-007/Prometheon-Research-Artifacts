import sys
from typing import List, Tuple, Optional

class SudokuSolver:
    def __init__(self, board: List[List[int]]):
        self.board = [row[:] for row in board]
        self.original = [row[:] for row in board]
    
    def is_valid(self, row: int, col: int, num: int) -> bool:
        for x in range(9):
            if self.board[row][x] == num:
                return False
        
        for x in range(9):
            if self.board[x][col] == num:
                return False
        
        start_row = row - row % 3
        start_col = col - col % 3
        for i in range(3):
            for j in range(3):
                if self.board[i + start_row][j + start_col] == num:
                    return False
        
        return True
    
    def find_empty(self) -> Optional[Tuple[int, int]]:
        for i in range(9):
            for j in range(9):
                if self.board[i][j] == 0:
                    return (i, j)
        return None
    
    def solve(self) -> bool:
        empty = self.find_empty()
        if not empty:
            return True
        
        row, col = empty
        for num in range(1, 10):
            if self.is_valid(row, col, num):
                self.board[row][col] = num
                
                if self.solve():
                    return True
                
                self.board[row][col] = 0
        
        return False
    
    def display(self) -> str:
        result = []
        for i in range(9):
            if i % 3 == 0 and i != 0:
                result.append("-" * 25)
            row_str = ""
            for j in range(9):
                if j % 3 == 0 and j != 0:
                    row_str += "| "
                row_str += str(self.board[i][j]) + " "
            result.append(row_str)
        return "\n".join(result)
    
    def display_original(self) -> str:
        result = []
        for i in range(9):
            if i % 3 == 0 and i != 0:
                result.append("-" * 25)
            row_str = ""
            for j in range(9):
                if j % 3 == 0 and j != 0:
                    row_str += "| "
                row_str += str(self.original[i][j]) + " "
            result.append(row_str)
        return "\n".join(result)

def main():
    puzzle = [
        [5, 3, 0, 0, 7, 0, 0, 0, 0],
        [6, 0, 0, 1, 9, 5, 0, 0, 0],
        [0, 9, 8, 0, 0, 0, 0, 6, 0],
        [8, 0, 0, 0, 6, 0, 0, 0, 3],
        [4, 0, 0, 8, 0, 3, 0, 0, 1],
        [7, 0, 0, 0, 2, 0, 0, 0, 6],
        [0, 6, 0, 0, 0, 0, 2, 8, 0],
        [0, 0, 0, 4, 1, 9, 0, 0, 5],
        [0, 0, 0, 0, 8, 0, 0, 7, 9]
    ]
    
    solver = SudokuSolver(puzzle)
    
    print("Original Puzzle:")
    print(solver.display_original())
    print("\n" + "="*25 + "\n")
    
    if solver.solve():
        print("Solved Puzzle:")
        print(solver.display())
    else:
        print("No solution exists for this puzzle.")

if __name__ == "__main__":
    main()
