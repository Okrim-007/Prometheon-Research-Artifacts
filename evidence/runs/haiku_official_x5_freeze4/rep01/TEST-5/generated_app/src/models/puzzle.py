class Puzzle:
    def __init__(self, grid, puzzle_id=None):
        self.id = puzzle_id
        self.grid = grid

class SolverState:
    def __init__(self):
        self.candidates = [[set(range(1, 10)) for _ in range(9)] for _ in range(9)]
        self.conflicts = []

class SolveResult:
    def __init__(self, puzzle_id, solved_grid, elapsed_ms):
        self.puzzle_id = puzzle_id
        self.solved_grid = solved_grid
        self.elapsed_ms = elapsed_ms
