import tkinter as tk
from tkinter import messagebox
from src.solver.engine import SudokuSolver
from src.solver.validator import validate_grid
from src.models.puzzle import Puzzle, SolveResult
from src.utils.timer import Timer

class GUIInterface:
    def __init__(self, db):
        self.db = db
        self.root = tk.Tk()
        self.root.title("Sudoku Solver")
        self.entries = []
        self.setup_ui()
    
    def setup_ui(self):
        frame = tk.Frame(self.root)
        frame.pack(padx=10, pady=10)
        
        for i in range(9):
            row_entries = []
            for j in range(9):
                entry = tk.Entry(frame, width=2, font=("Arial", 14), justify="center")
                entry.grid(row=i, column=j, padx=2, pady=2)
                row_entries.append(entry)
            self.entries.append(row_entries)
        
        button_frame = tk.Frame(self.root)
        button_frame.pack(pady=10)
        tk.Button(button_frame, text="Solve", command=self.solve).pack(side=tk.LEFT, padx=5)
        tk.Button(button_frame, text="Clear", command=self.clear).pack(side=tk.LEFT, padx=5)
    
    def solve(self):
        grid = []
        for i in range(9):
            row = []
            for j in range(9):
                val = self.entries[i][j].get().strip()
                row.append(int(val) if val else 0)
            grid.append(row)
        
        if not validate_grid(grid):
            messagebox.showerror("Error", "Invalid puzzle")
            return
        
        timer = Timer()
        solver = SudokuSolver(grid)
        solved = solver.solve()
        elapsed = timer.elapsed_time()
        
        if solved:
            for i in range(9):
                for j in range(9):
                    self.entries[i][j].delete(0, tk.END)
                    self.entries[i][j].insert(0, str(solved[i][j]))
            messagebox.showinfo("Success", f"Solved in {elapsed}ms")
        else:
            messagebox.showerror("Error", "No solution found")
    
    def clear(self):
        for i in range(9):
            for j in range(9):
                self.entries[i][j].delete(0, tk.END)
    
    def run(self):
        self.root.mainloop()

def launch_gui(db):
    gui = GUIInterface(db)
    gui.run()
