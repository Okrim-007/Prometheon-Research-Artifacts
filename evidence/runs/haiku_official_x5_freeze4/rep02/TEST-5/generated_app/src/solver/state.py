class SolverState:
    def __init__(self):
        self.candidates = [[set(range(1, 10)) for _ in range(9)] for _ in range(9)]
        self.conflicts = []

def initialize_state(grid):
    state = SolverState()
    for i in range(9):
        for j in range(9):
            if grid[i][j] != 0:
                state.candidates[i][j] = set()
            else:
                update_candidates(state, grid, i, j)
    return state

def update_candidates(state, grid, row, col):
    if grid[row][col] != 0:
        state.candidates[row][col] = set()
        return
    
    candidates = set(range(1, 10))
    
    for j in range(9):
        if grid[row][j] != 0:
            candidates.discard(grid[row][j])
    
    for i in range(9):
        if grid[i][col] != 0:
            candidates.discard(grid[i][col])
    
    box_row, box_col = 3 * (row // 3), 3 * (col // 3)
    for i in range(box_row, box_row + 3):
        for j in range(box_col, box_col + 3):
            if grid[i][j] != 0:
                candidates.discard(grid[i][j])
    
    state.candidates[row][col] = candidates
