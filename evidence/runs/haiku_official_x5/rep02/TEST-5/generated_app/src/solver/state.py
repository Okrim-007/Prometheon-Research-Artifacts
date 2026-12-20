class SolverState:
    def __init__(self, grid):
        self.grid = [row[:] for row in grid]
        self.candidates = self.initialize_candidates()
    
    def initialize_candidates(self):
        candidates = [[set(range(1, 10)) for _ in range(9)] for _ in range(9)]
        for i in range(9):
            for j in range(9):
                if self.grid[i][j] != 0:
                    candidates[i][j] = set()
                else:
                    self.update_candidates(candidates, i, j)
        return candidates
    
    def update_candidates(self, candidates, row, col):
        if self.grid[row][col] != 0:
            candidates[row][col] = set()
            return
        
        forbidden = set()
        for j in range(9):
            if self.grid[row][j] != 0:
                forbidden.add(self.grid[row][j])
        
        for i in range(9):
            if self.grid[i][col] != 0:
                forbidden.add(self.grid[i][col])
        
        box_row, box_col = 3 * (row // 3), 3 * (col // 3)
        for i in range(box_row, box_row + 3):
            for j in range(box_col, box_col + 3):
                if self.grid[i][j] != 0:
                    forbidden.add(self.grid[i][j])
        
        candidates[row][col] = set(range(1, 10)) - forbidden

def initialize_state(grid):
    return SolverState(grid)
