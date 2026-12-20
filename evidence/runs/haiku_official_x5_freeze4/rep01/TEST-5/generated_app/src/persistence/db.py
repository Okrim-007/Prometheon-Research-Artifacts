import sqlite3
import json
from pathlib import Path

class Database:
    def __init__(self, db_path="sudoku.db"):
        self.db_path = db_path
        self.conn = sqlite3.connect(db_path)
        self.cursor = self.conn.cursor()
    
    def save_puzzle(self, puzzle, result):
        grid_json = json.dumps(puzzle.grid)
        solved_json = json.dumps(result.solved_grid) if result.solved_grid else None
        
        self.cursor.execute(
            "INSERT INTO puzzles (grid, solved_grid, elapsed_ms) VALUES (?, ?, ?)",
            (grid_json, solved_json, result.elapsed_ms)
        )
        self.conn.commit()
        return self.cursor.lastrowid
    
    def load_puzzle(self, puzzle_id):
        self.cursor.execute("SELECT grid, solved_grid FROM puzzles WHERE id = ?", (puzzle_id,))
        row = self.cursor.fetchone()
        if row:
            return json.loads(row[0]), json.loads(row[1]) if row[1] else None
        return None, None
    
    def get_history(self, limit=10):
        self.cursor.execute(
            "SELECT id, grid FROM puzzles ORDER BY created_at DESC LIMIT ?",
            (limit,)
        )
        return [(row[0], json.loads(row[1])) for row in self.cursor.fetchall()]
    
    def close(self):
        self.conn.close()
