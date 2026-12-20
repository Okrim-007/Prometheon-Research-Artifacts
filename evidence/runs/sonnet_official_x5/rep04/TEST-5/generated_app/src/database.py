import sqlite3
import datetime
import os

DB_PATH = "sudoku.db"

def init_database():
    """Initialize database schema if not exists."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS puzzles (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            grid TEXT NOT NULL,
            created_at TEXT NOT NULL
        )
    """)
    
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS solutions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            puzzle_id INTEGER NOT NULL,
            grid TEXT NOT NULL,
            solve_time_ms REAL NOT NULL,
            created_at TEXT NOT NULL,
            FOREIGN KEY (puzzle_id) REFERENCES puzzles(id)
        )
    """)
    
    conn.commit()
    conn.close()

def save_puzzle(grid):
    """Save puzzle to database and return puzzle_id."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    grid_str = "|".join([",".join(map(str, row)) for row in grid])
    timestamp = datetime.datetime.now().isoformat()
    
    cursor.execute(
        "INSERT INTO puzzles (grid, created_at) VALUES (?, ?)",
        (grid_str, timestamp)
    )
    
    puzzle_id = cursor.lastrowid
    conn.commit()
    conn.close()
    
    return puzzle_id

def save_solution(puzzle_id, grid, solve_time_ms):
    """Save solution to database."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    grid_str = "|".join([",".join(map(str, row)) for row in grid])
    timestamp = datetime.datetime.now().isoformat()
    
    cursor.execute(
        "INSERT INTO solutions (puzzle_id, grid, solve_time_ms, created_at) VALUES (?, ?, ?, ?)",
        (puzzle_id, grid_str, solve_time_ms, timestamp)
    )
    
    conn.commit()
    conn.close()

def load_puzzle(puzzle_id):
    """Load puzzle from database by ID."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    cursor.execute("SELECT grid FROM puzzles WHERE id = ?", (puzzle_id,))
    row = cursor.fetchone()
    conn.close()
    
    if row is None:
        return None
    
    grid_str = row[0]
    grid = [[int(cell) for cell in row.split(",")] for row in grid_str.split("|")]
    return grid

def load_solution(puzzle_id):
    """Load solution from database by puzzle_id."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    cursor.execute(
        "SELECT grid, solve_time_ms FROM solutions WHERE puzzle_id = ? ORDER BY id DESC LIMIT 1",
        (puzzle_id,)
    )
    row = cursor.fetchone()
    conn.close()
    
    if row is None:
        return None, None
    
    grid_str, solve_time_ms = row
    grid = [[int(cell) for cell in row.split(",")] for row in grid_str.split("|")]
    return grid, solve_time_ms
