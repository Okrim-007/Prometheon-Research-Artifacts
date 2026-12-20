from src.solver.validator import validate_grid
from src.solver.engine import SudokuSolver
from src.models.puzzle import Puzzle, SolveResult
from src.utils.timer import Timer

class CLIInterface:
    def __init__(self, db):
        self.db = db
    
    def run(self):
        while True:
            print("\n=== Sudoku Solver ===")
            print("1. Solve new puzzle")
            print("2. Load puzzle from history")
            print("3. Exit")
            choice = input("Choose option: ").strip()
            
            if choice == "1":
                self.solve_new_puzzle()
            elif choice == "2":
                self.load_and_solve()
            elif choice == "3":
                break
            else:
                print("Invalid choice")
    
    def solve_new_puzzle(self):
        grid = self.get_puzzle_input()
        if grid is None:
            return
        
        if not validate_grid(grid):
            print("Invalid puzzle grid")
            return
        
        puzzle = Puzzle(grid=grid)
        self.display_grid(puzzle.grid, "Input Puzzle")
        
        timer = Timer()
        solver = SudokuSolver(puzzle.grid)
        solved_grid = solver.solve()
        elapsed = timer.elapsed_time()
        
        if solved_grid:
            self.display_grid(solved_grid, "Solved Puzzle")
            result = SolveResult(puzzle_id=None, solved_grid=solved_grid, elapsed_ms=elapsed)
            puzzle_id = self.db.save_puzzle(puzzle, result)
            print(f"Puzzle saved with ID: {puzzle_id}")
        else:
            print("No solution found")
    
    def load_and_solve(self):
        history = self.db.get_history(limit=10)
        if not history:
            print("No puzzles in history")
            return
        
        for idx, (pid, grid) in enumerate(history, 1):
            print(f"{idx}. Puzzle {pid}")
        
        try:
            choice = int(input("Select puzzle: ")) - 1
            if 0 <= choice < len(history):
                pid, grid = history[choice]
                self.display_grid(grid, "Loaded Puzzle")
                timer = Timer()
                solver = SudokuSolver(grid)
                solved_grid = solver.solve()
                elapsed = timer.elapsed_time()
                if solved_grid:
                    self.display_grid(solved_grid, "Solved Puzzle")
                    print(f"Solved in {elapsed}ms")
        except (ValueError, IndexError):
            print("Invalid selection")
    
    def get_puzzle_input(self):
        print("Enter 9x9 Sudoku grid (0 for empty cells, space-separated):")
        grid = []
        for i in range(9):
            while True:
                try:
                    row = list(map(int, input(f"Row {i+1}: ").split()))
                    if len(row) != 9 or not all(0 <= x <= 9 for x in row):
                        print("Invalid row. Enter 9 numbers (0-9)")
                        continue
                    grid.append(row)
                    break
                except ValueError:
                    print("Invalid input. Enter 9 space-separated numbers")
        return grid
    
    def display_grid(self, grid, title="Grid"):
        print(f"\n{title}:")
        for i in range(9):
            if i % 3 == 0 and i != 0:
                print("-" * 25)
            row_str = ""
            for j in range(9):
                if j % 3 == 0 and j != 0:
                    row_str += "| "
                row_str += str(grid[i][j]) + " "
            print(row_str)
    
    def show_result(self, result):
        print(f"Solved in {result.elapsed_ms}ms")
