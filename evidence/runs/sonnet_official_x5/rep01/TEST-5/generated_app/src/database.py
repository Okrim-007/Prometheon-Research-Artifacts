import sqlite3
from pathlib import Path

DB_PATH = Path("sudoku.db")

def init_database():
    """Initialize database and create tables if they don't exist."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS puzzles (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            grid_json TEXT NOT NULL,
            created_at TEXT NOT NULL,
            is_solved INTEGER DEFAULT 0
        )
    """)
    
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS solutions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            puzzle_id INTEGER NOT NULL,
            solution_json TEXT NOT NULL,
            computation_time_ms REAL NOT NULL,
            solved_at TEXT NOT NULL,
            FOREIGN KEY (puzzle_id) REFERENCES puzzles(id)
        )
    """)
    
    conn.commit()
    conn.close()

def get_connection():
    """Return a connection to the database."""
    return sqlite3.connect(DB_PATH)
