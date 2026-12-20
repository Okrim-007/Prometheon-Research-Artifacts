import sqlite3
import json
from datetime import datetime
from database import get_connection

def save_puzzle(grid):
    """Save a puzzle grid to the database and return its ID."""
    conn = get_connection()
    cursor = conn.cursor()
    
    grid_json = json.dumps(grid)
    created_at = datetime.now().isoformat()
    
    cursor.execute(
        "INSERT INTO puzzles (grid_json, created_at, is_solved) VALUES (?, ?, ?)",
        (grid_json, created_at, 0)
    )
    
    puzzle_id = cursor.lastrowid
    conn.commit()
    conn.close()
    
    return puzzle_id

def get_puzzle(puzzle_id):
    """Retrieve a puzzle by ID. Returns (id, grid, created_at, is_solved) or None."""
    conn = get_connection()
    cursor = conn.cursor()
    
    cursor.execute(
        "SELECT id, grid_json, created_at, is_solved FROM puzzles WHERE id = ?",
        (puzzle_id,)
    )
    
    row = cursor.fetchone()
    conn.close()
    
    if row:
        return (row[0], json.loads(row[1]), row[2], row[3])
    return None

def update_puzzle_solved(puzzle_id):
    """Mark a puzzle as solved."""
    conn = get_connection()
    cursor = conn.cursor()
    
    cursor.execute(
        "UPDATE puzzles SET is_solved = 1 WHERE id = ?",
        (puzzle_id,)
    )
    
    conn.commit()
    conn.close()

def save_solution(puzzle_id, solution_grid, computation_time_ms):
    """Save a solution for a puzzle."""
    conn = get_connection()
    cursor = conn.cursor()
    
    solution_json = json.dumps(solution_grid)
    solved_at = datetime.now().isoformat()
    
    cursor.execute(
        "INSERT INTO solutions (puzzle_id, solution_json, computation_time_ms, solved_at) VALUES (?, ?, ?, ?)",
        (puzzle_id, solution_json, computation_time_ms, solved_at)
    )
    
    conn.commit()
    conn.close()

def get_solution_by_puzzle_id(puzzle_id):
    """Retrieve the solution for a puzzle. Returns (id, solution_grid, computation_time_ms, solved_at) or None."""
    conn = get_connection()
    cursor = conn.cursor()
    
    cursor.execute(
        "SELECT id, solution_json, computation_time_ms, solved_at FROM solutions WHERE puzzle_id = ?",
        (puzzle_id,)
    )
    
    row = cursor.fetchone()
    conn.close()
    
    if row:
        return (row[0], json.loads(row[1]), row[2], row[3])
    return None
