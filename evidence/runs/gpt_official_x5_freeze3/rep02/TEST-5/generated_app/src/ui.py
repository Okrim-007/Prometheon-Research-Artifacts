import tkinter as tk
from tkinter import messagebox, filedialog
from src.sudoku_puzzle import SudokuPuzzle
from src.solver import solve_sudoku
from src.persistence import save_puzzle, load_puzzle


class SudokuUI:
    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("Sudoku Solver")
        self.entries = []  # 9x9 grid of Entry widgets
        self._build_grid()
        self._build_buttons()

    def _build_grid(self) -> None:
        frame = tk.Frame(self.root)
        frame.pack(padx=10, pady=10)
        self.entries = []
        for r in range(9):
            row_entries = []
            for c in range(9):
                e = tk.Entry(frame, width=2, font=("Arial", 18), justify='center')
                e.grid(row=r, column=c, padx=1, pady=1)
                row_entries.append(e)
            self.entries.append(row_entries)

    def _build_buttons(self) -> None:
        frame = tk.Frame(self.root)
        frame.pack(pady=5)

        btn_solve = tk.Button(frame, text="Solve", command=self.solve)
        btn_solve.grid(row=0, column=0, padx=5)

        btn_clear = tk.Button(frame, text="Clear", command=self.clear_grid)
        btn_clear.grid(row=0, column=1, padx=5)

        btn_load = tk.Button(frame, text="Load", command=self.load)
        btn_load.grid(row=0, column=2, padx=5)

        btn_save = tk.Button(frame, text="Save", command=self.save)
        btn_save.grid(row=0, column=3, padx=5)

        btn_steps = tk.Button(frame, text="Show Steps", command=self.show_steps)
        btn_steps.grid(row=0, column=4, padx=5)

        self.steps_window = None
        self.last_solver_result = None

    def get_puzzle_from_ui(self) -> SudokuPuzzle:
        grid = []
        for r in range(9):
            row = []
            for c in range(9):
                val = self.entries[r][c].get().strip()
                if val == '':
                    row.append(0)
                else:
                    try:
                        ival = int(val)
                        if 1 <= ival <= 9:
                            row.append(ival)
                        else:
                            raise ValueError
                    except ValueError:
                        messagebox.showerror("Invalid input", f"Cell ({r+1},{c+1}) must be empty or a digit 1-9.")
                        raise
            grid.append(row)
        return SudokuPuzzle(grid)

    def set_puzzle_to_ui(self, puzzle: SudokuPuzzle) -> None:
        for r in range(9):
            for c in range(9):
                val = puzzle.grid[r][c]
                self.entries[r][c].delete(0, tk.END)
                if val != 0:
                    self.entries[r][c].insert(0, str(val))

    def solve(self) -> None:
        try:
            puzzle = self.get_puzzle_from_ui()
        except Exception:
            return
        solver_result = solve_sudoku(puzzle)
        self.last_solver_result = solver_result
        if solver_result.success:
            solved_puzzle = SudokuPuzzle(solver_result.solved_grid)
            self.set_puzzle_to_ui(solved_puzzle)
            messagebox.showinfo("Solved", "Sudoku puzzle solved successfully.")
        else:
            messagebox.showwarning("No solution", "No solution found for the given puzzle.")

    def clear_grid(self) -> None:
        for r in range(9):
            for c in range(9):
                self.entries[r][c].delete(0, tk.END)
        self.last_solver_result = None

    def load(self) -> None:
        filename = filedialog.askopenfilename(
            title="Load Sudoku Puzzle",
            filetypes=[("JSON files", "*.json"), ("All files", "*")])
        if not filename:
            return
        try:
            puzzle = load_puzzle(filename)
            self.set_puzzle_to_ui(puzzle)
            self.last_solver_result = None
        except Exception as e:
            messagebox.showerror("Load error", f"Failed to load puzzle: {e}")

    def save(self) -> None:
        try:
            puzzle = self.get_puzzle_from_ui()
        except Exception:
            return
        filename = filedialog.asksaveasfilename(
            title="Save Sudoku Puzzle",
            defaultextension=".json",
            filetypes=[("JSON files", "*.json"), ("All files", "*")])
        if not filename:
            return
        try:
            save_puzzle(puzzle, filename)
            messagebox.showinfo("Saved", "Puzzle saved successfully.")
        except Exception as e:
            messagebox.showerror("Save error", f"Failed to save puzzle: {e}")

    def show_steps(self) -> None:
        if not self.last_solver_result:
            messagebox.showinfo("No steps", "No solving steps available. Solve a puzzle first.")
            return
        if self.steps_window and tk.Toplevel.winfo_exists(self.steps_window):
            self.steps_window.lift()
            return
        self.steps_window = tk.Toplevel(self.root)
        self.steps_window.title("Solving Steps")
        text = tk.Text(self.steps_window, width=50, height=30, wrap=tk.WORD)
        text.pack(padx=10, pady=10)
        for step in self.last_solver_result.steps:
            text.insert(tk.END, step + "\n")
        text.config(state=tk.DISABLED)


def run_ui() -> None:
    root = tk.Tk()
    app = SudokuUI(root)
    root.mainloop()


if __name__ == "__main__":
    run_ui()
