import sqlite3
import json
from datetime import datetime
from pathlib import Path

DB_PATH = Path("sudoku.db")

def init_database():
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
            solution_grid TEXT NOT NULL,
            solve_time_ms REAL NOT NULL,
            solved_at TEXT NOT NULL,
            FOREIGN KEY (puzzle_id) REFERENCES puzzles(id)
        )
    """)
    conn.commit()
    conn.close()

def save_puzzle(grid):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    grid_json = json.dumps(grid)
    created_at = datetime.now().isoformat()
    cursor.execute(
        "INSERT INTO puzzles (grid, created_at) VALUES (?, ?)",
        (grid_json, created_at)
    )
    puzzle_id = cursor.lastrowid
    conn.commit()
    conn.close()
    return puzzle_id

def save_solution(puzzle_id, solution_grid, solve_time_ms):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    solution_json = json.dumps(solution_grid)
    solved_at = datetime.now().isoformat()
    cursor.execute(
        "INSERT INTO solutions (puzzle_id, solution_grid, solve_time_ms, solved_at) VALUES (?, ?, ?, ?)",
        (puzzle_id, solution_json, solve_time_ms, solved_at)
    )
    solution_id = cursor.lastrowid
    conn.commit()
    conn.close()
    return solution_id

def load_puzzle(puzzle_id):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("SELECT grid FROM puzzles WHERE id = ?", (puzzle_id,))
    row = cursor.fetchone()
    conn.close()
    if row:
        return json.loads(row[0])
    return None

def load_solution(puzzle_id):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute(
        "SELECT solution_grid, solve_time_ms FROM solutions WHERE puzzle_id = ? ORDER BY id DESC LIMIT 1",
        (puzzle_id,)
    )
    row = cursor.fetchone()
    conn.close()
    if row:
        return json.loads(row[0]), row[1]
    return None, None
