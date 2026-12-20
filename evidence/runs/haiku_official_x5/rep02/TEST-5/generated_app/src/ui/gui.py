import tkinter as tk
from tkinter import messagebox
from src.solver.validator import validate_grid
from src.solver.engine import SudokuSolver

class GUIInterface:
    def __init__(self, root):
        self.root = root
        self.root.title("Sudoku Solver")
        self.entries = []
        self.solver = SudokuSolver()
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
    
    def solve(self):
        grid = self.get_grid()
        if not validate_grid(grid):
            messagebox.showerror("Error", "Invalid puzzle state.")
            return
        
        result = self.solver.solve(grid)
        if result:
            self.set_grid(result['grid'])
            messagebox.showinfo("Success", f"Solved in {result['time']:.3f} seconds")
        else:
            messagebox.showerror("Error", "No solution found.")
    
    def clear(self):
        for i in range(9):
            for j in range(9):
                self.entries[i][j].delete(0, tk.END)

def launch_gui():
    root = tk.Tk()
    gui = GUIInterface(root)
    root.mainloop()
