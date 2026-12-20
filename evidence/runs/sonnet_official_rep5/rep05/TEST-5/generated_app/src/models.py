import sqlite3
import json
from datetime import datetime
from database import get_connection

def save_puzzle(initial_state):
    conn = get_connection()
    cursor = conn.cursor()
    
    state_json = json.dumps(initial_state)
    created_at = datetime.now().isoformat()
    
    cursor.execute(
        "INSERT INTO puzzles (initial_state, created_at, is_solved) VALUES (?, ?, ?)",
        (state_json, created_at, 0)
    )
    
    puzzle_id = cursor.lastrowid
    conn.commit()
    conn.close()
    
    return puzzle_id

def get_puzzle(puzzle_id):
    conn = get_connection()
    cursor = conn.cursor()
    
    cursor.execute(
        "SELECT id, initial_state, created_at, is_solved FROM puzzles WHERE id = ?",
        (puzzle_id,)
    )
    
    row = cursor.fetchone()
    conn.close()
    
    if row:
        return {
            'id': row[0],
            'initial_state': json.loads(row[1]),
            'created_at': row[2],
            'is_solved': row[3]
        }
    return None

def update_puzzle_solved(puzzle_id):
    conn = get_connection()
    cursor = conn.cursor()
    
    cursor.execute(
        "UPDATE puzzles SET is_solved = 1 WHERE id = ?",
        (puzzle_id,)
    )
    
    conn.commit()
    conn.close()

def save_solution(puzzle_id, solved_state, computation_time_ms):
    conn = get_connection()
    cursor = conn.cursor()
    
    state_json = json.dumps(solved_state)
    solved_at = datetime.now().isoformat()
    
    cursor.execute(
        "INSERT INTO solutions (puzzle_id, solved_state, computation_time_ms, solved_at) VALUES (?, ?, ?, ?)",
        (puzzle_id, state_json, computation_time_ms, solved_at)
    )
    
    solution_id = cursor.lastrowid
    conn.commit()
    conn.close()
    
    return solution_id

def get_solution_by_puzzle_id(puzzle_id):
    conn = get_connection()
    cursor = conn.cursor()
    
    cursor.execute(
        "SELECT id, puzzle_id, solved_state, computation_time_ms, solved_at FROM solutions WHERE puzzle_id = ?",
        (puzzle_id,)
    )
    
    row = cursor.fetchone()
    conn.close()
    
    if row:
        return {
            'id': row[0],
            'puzzle_id': row[1],
            'solved_state': json.loads(row[2]),
            'computation_time_ms': row[3],
            'solved_at': row[4]
        }
    return None
