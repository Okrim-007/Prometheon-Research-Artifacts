import tkinter as tk
from tkinter import messagebox, ttk
from src.solver.validator import validate_grid
from src.persistence.db import Database

class GUIInterface:
    def __init__(self, root):
        self.root = root
        self.root.title("Sudoku Solver")
        self.db = Database()
        self.entries = []
        self.setup_ui()
    
    def setup_ui(self):
        frame = ttk.Frame(self.root, padding="10")
        frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        ttk.Label(frame, text="Sudoku Puzzle (0 for empty)").grid(row=0, column=0, columnspan=9)
        
        self.entries = []
        for i in range(9):
            row_entries = []
            for j in range(9):
                entry = ttk.Entry(frame, width=2, justify='center')
                entry.grid(row=i+1, column=j, padx=2, pady=2)
                row_entries.append(entry)
            self.entries.append(row_entries)
        
        ttk.Button(frame, text="Solve", command=self.solve_puzzle).grid(row=10, column=0, columnspan=9, pady=10)
    
    def get_grid(self):
        grid = []
        for i in range(9):
            row = []
            for j in range(9):
                val = self.entries[i][j].get().strip()
                row.append(int(val) if val else 0)
            grid.append(row)
        return grid
    
    def set_grid(self, grid):
        for i in range(9):
            for j in range(9):
                self.entries[i][j].delete(0, tk.END)
                if grid[i][j] != 0:
                    self.entries[i][j].insert(0, str(grid[i][j]))
    
    def solve_puzzle(self):
        try:
            grid = self.get_grid()
            if not validate_grid(grid):
                messagebox.showerror("Error", "Invalid grid")
                return
            from src.solver.engine import solve
            result = solve(grid)
            if result.solved:
                self.set_grid(result.grid)
                messagebox.showinfo("Success", f"Solved in {result.steps} steps")
            else:
                messagebox.showerror("Error", result.error)
        except Exception as e:
            messagebox.showerror("Error", str(e))

def launch_gui():
    root = tk.Tk()
    gui = GUIInterface(root)
    root.mainloop()
