import sqlite3
import json
from datetime import datetime
from src.persistence.schema import init_database

class Database:
    def __init__(self, db_path="sudoku.db"):
        self.db_path = db_path
        init_database()
    
    def save_puzzle(self, grid, result):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        grid_json = json.dumps(grid)
        result_json = json.dumps(result)
        timestamp = datetime.now().isoformat()
        
        cursor.execute(
            "INSERT INTO puzzles (grid, result, timestamp) VALUES (?, ?, ?)",
            (grid_json, result_json, timestamp)
        )
        conn.commit()
        conn.close()
    
    def load_puzzle(self, puzzle_id):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute("SELECT grid, result FROM puzzles WHERE id = ?", (puzzle_id,))
        row = cursor.fetchone()
        conn.close()
        
        if row:
            return {
                'grid': json.loads(row[0]),
                'result': json.loads(row[1])
            }
        return None
    
    def get_history(self, limit=10):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute(
            "SELECT id, timestamp, grid FROM puzzles ORDER BY timestamp DESC LIMIT ?",
            (limit,)
        )
        rows = cursor.fetchall()
        conn.close()
        
        return [(row[0], row[1], json.loads(row[2])) for row in rows]

def save_puzzle(grid, result):
    db = Database()
    db.save_puzzle(grid, result)

def load_puzzle(puzzle_id):
    db = Database()
    return db.load_puzzle(puzzle_id)
