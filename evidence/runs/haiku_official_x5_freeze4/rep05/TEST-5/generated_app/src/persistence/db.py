import sqlite3
import os
from datetime import datetime
from src.models import Puzzle

class Database:
    def __init__(self, db_path="sudoku_solver.db"):
        self.db_path = db_path
        self.init_db()
    
    def init_db(self):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS puzzles (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                grid TEXT NOT NULL,
                solution TEXT,
                difficulty TEXT,
                timestamp TEXT,
                solved INTEGER DEFAULT 0
            )
        """)
        conn.commit()
        conn.close()
    
    def save_puzzle(self, grid, solution=None, difficulty="unknown"):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        grid_str = ",".join(str(cell) for row in grid for cell in row)
        solution_str = ",".join(str(cell) for row in solution for cell in row) if solution else None
        timestamp = datetime.now().isoformat()
        cursor.execute("""
            INSERT INTO puzzles (grid, solution, difficulty, timestamp, solved)
            VALUES (?, ?, ?, ?, ?)
        """, (grid_str, solution_str, difficulty, timestamp, 1 if solution else 0))
        conn.commit()
        puzzle_id = cursor.lastrowid
        conn.close()
        return puzzle_id
    
    def load_puzzle(self, puzzle_id):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute("SELECT grid, solution, difficulty, timestamp FROM puzzles WHERE id = ?", (puzzle_id,))
        row = cursor.fetchone()
        conn.close()
        if row:
            grid = [list(map(int, row[0].split(",")[i*9:(i+1)*9])) for i in range(9)]
            solution = [list(map(int, row[1].split(",")[i*9:(i+1)*9])) for i in range(9)] if row[1] else None
            return Puzzle(grid, row[2], row[3], puzzle_id)
        return None
    
    def get_puzzle_history(self, limit=10):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute("SELECT id, difficulty, timestamp, solved FROM puzzles ORDER BY timestamp DESC LIMIT ?", (limit,))
        rows = cursor.fetchall()
        conn.close()
        return rows

def init_db():
    db = Database()
    return db

def save_puzzle(grid, solution=None, difficulty="unknown"):
    db = Database()
    return db.save_puzzle(grid, solution, difficulty)

def load_puzzle(puzzle_id):
    db = Database()
    return db.load_puzzle(puzzle_id)

def get_puzzle_history(limit=10):
    db = Database()
    return db.get_puzzle_history(limit)
