import sqlite3
import datetime
import os

DB_PATH = "sudoku.db"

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
    
    grid_str = "|".join([",".join(map(str, row)) for row in grid])
    timestamp = datetime.datetime.now().isoformat()
    
    cursor.execute(
        "INSERT INTO puzzles (grid_data, created_at) VALUES (?, ?)",
        (grid_str, timestamp)
    )
    
    puzzle_id = cursor.lastrowid
    conn.commit()
    conn.close()
    
    return puzzle_id

def save_solution(puzzle_id, grid, solve_time_ms):
    """Save a solution grid linked to a puzzle."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    grid_str = "|".join([",".join(map(str, row)) for row in grid])
    timestamp = datetime.datetime.now().isoformat()
    
    cursor.execute(
        "INSERT INTO solutions (puzzle_id, grid_data, solve_time_ms, created_at) VALUES (?, ?, ?, ?)",
        (puzzle_id, grid_str, solve_time_ms, timestamp)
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
    
    if row is None:
        return None
    
    grid_str = row[0]
    grid = [[int(cell) for cell in row_str.split(",")] for row_str in grid_str.split("|")]
    return grid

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
    
    if row is None:
        return None, None
    
    grid_str, solve_time_ms = row
    grid = [[int(cell) for cell in row_str.split(",")] for row_str in grid_str.split("|")]
    return grid, solve_time_ms
