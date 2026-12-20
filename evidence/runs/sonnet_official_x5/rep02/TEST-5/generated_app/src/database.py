import sqlite3
import json
from datetime import datetime
from pathlib import Path

DB_PATH = Path("sudoku.db")

def init_database():
    """Initialize SQLite database with schema for puzzles and solutions."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS puzzles (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            grid_data TEXT NOT NULL,
            created_at TEXT NOT NULL
        )
    """)
    
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS solutions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            puzzle_id INTEGER NOT NULL,
            grid_data TEXT NOT NULL,
            solve_time_ms REAL NOT NULL,
            created_at TEXT NOT NULL,
            FOREIGN KEY (puzzle_id) REFERENCES puzzles(id)
        )
    """)
    
    conn.commit()
    conn.close()

def save_puzzle(grid):
    """Save a puzzle grid to database and return its ID."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    grid_json = json.dumps(grid)
    timestamp = datetime.now().isoformat()
    
    cursor.execute(
        "INSERT INTO puzzles (grid_data, created_at) VALUES (?, ?)",
        (grid_json, timestamp)
    )
    
    puzzle_id = cursor.lastrowid
    conn.commit()
    conn.close()
    
    return puzzle_id

def save_solution(puzzle_id, grid, solve_time_ms):
    """Save a solution grid linked to a puzzle."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    grid_json = json.dumps(grid)
    timestamp = datetime.now().isoformat()
    
    cursor.execute(
        "INSERT INTO solutions (puzzle_id, grid_data, solve_time_ms, created_at) VALUES (?, ?, ?, ?)",
        (puzzle_id, grid_json, solve_time_ms, timestamp)
    )
    
    conn.commit()
    conn.close()

def load_puzzle(puzzle_id):
    """Load a puzzle grid by ID."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    cursor.execute("SELECT grid_data FROM puzzles WHERE id = ?", (puzzle_id,))
    row = cursor.fetchone()
    conn.close()
    
    if row:
        return json.loads(row[0])
    return None

def load_solution(puzzle_id):
    """Load the most recent solution for a puzzle ID."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    cursor.execute(
        "SELECT grid_data, solve_time_ms FROM solutions WHERE puzzle_id = ? ORDER BY created_at DESC LIMIT 1",
        (puzzle_id,)
    )
    row = cursor.fetchone()
    conn.close()
    
    if row:
        return json.loads(row[0]), row[1]
    return None, None
