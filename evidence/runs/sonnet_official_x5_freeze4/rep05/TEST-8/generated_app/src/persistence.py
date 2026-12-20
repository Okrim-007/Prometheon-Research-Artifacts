"""SQLite3 database operations for persisting solution traces and puzzle execution history."""
import sqlite3
import json
from pathlib import Path
from typing import List, Optional
from src.models import Solution, Move, PuzzleState


DB_PATH = Path.home() / 'puzzle_solutions.db'


def initialize_database() -> None:
    """Initialize the database schema."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS solutions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
            success INTEGER,
            total_moves INTEGER,
            final_state TEXT
        )
    ''')
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS moves (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            solution_id INTEGER,
            move_number INTEGER,
            items TEXT,
            from_bank TEXT,
            to_bank TEXT,
            FOREIGN KEY (solution_id) REFERENCES solutions(id)
        )
    ''')
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS reasoning_traces (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            solution_id INTEGER,
            move_number INTEGER,
            reasoning TEXT,
            FOREIGN KEY (solution_id) REFERENCES solutions(id)
        )
    ''')
    
    conn.commit()
    conn.close()


def persist_solution(solution: Solution) -> int:
    """Persist a solution to the database and return the solution ID."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    final_state_json = json.dumps({
        'left_bank': list(solution.final_state.left_bank),
        'right_bank': list(solution.final_state.right_bank),
        'boat_position': solution.final_state.boat_position,
        'move_number': solution.final_state.move_number
    })
    
    cursor.execute('''
        INSERT INTO solutions (success, total_moves, final_state)
        VALUES (?, ?, ?)
    ''', (1 if solution.success else 0, solution.total_moves, final_state_json))
    
    solution_id = cursor.lastrowid
    conn.commit()
    conn.close()
    
    return solution_id


def persist_move(solution_id: int, move: Move, reasoning: str = '') -> None:
    """Persist a move to the database."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    items_json = json.dumps(list(move.items))
    
    cursor.execute('''
        INSERT INTO moves (solution_id, move_number, items, from_bank, to_bank)
        VALUES (?, ?, ?, ?, ?)
    ''', (solution_id, move.move_number, items_json, move.from_bank, move.to_bank))
    
    if reasoning:
        cursor.execute('''
            INSERT INTO reasoning_traces (solution_id, move_number, reasoning)
            VALUES (?, ?, ?)
        ''', (solution_id, move.move_number, reasoning))
    
    conn.commit()
    conn.close()


def get_solution_history(limit: int = 10) -> List[dict]:
    """Retrieve recent solution history from the database."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    cursor.execute('''
        SELECT id, timestamp, success, total_moves, final_state
        FROM solutions
        ORDER BY timestamp DESC
        LIMIT ?
    ''', (limit,))
    
    solutions = []
    for row in cursor.fetchall():
        solutions.append({
            'id': row[0],
            'timestamp': row[1],
            'success': bool(row[2]),
            'total_moves': row[3],
            'final_state': json.loads(row[4])
        })
    
    conn.close()
    return solutions
