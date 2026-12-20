import sqlite3
import json
from typing import List, Optional
from pathlib import Path
from src.models import Solution, Move, PuzzleState, Entity, Bank


DB_PATH = Path("puzzle_solutions.db")


def initialize_database() -> None:
    """Initialize SQLite database schema."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS solutions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
            success INTEGER,
            move_count INTEGER,
            solution_data TEXT
        )
    """)
    
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS moves (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            solution_id INTEGER,
            move_number INTEGER,
            passenger TEXT,
            from_bank TEXT,
            to_bank TEXT,
            FOREIGN KEY (solution_id) REFERENCES solutions(id)
        )
    """)
    
    conn.commit()
    conn.close()


def persist_solution(solution: Solution) -> int:
    """Persist a solution to the database and return solution ID."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    solution_data = {
        'success': solution.success,
        'move_count': len(solution.moves),
        'moves': [{
            'passenger': move.passenger.value if move.passenger else None,
            'from_bank': move.from_bank.value,
            'to_bank': move.to_bank.value
        } for move in solution.moves]
    }
    
    cursor.execute(
        "INSERT INTO solutions (success, move_count, solution_data) VALUES (?, ?, ?)",
        (1 if solution.success else 0, len(solution.moves), json.dumps(solution_data))
    )
    
    solution_id = cursor.lastrowid
    conn.commit()
    conn.close()
    
    return solution_id


def persist_move(solution_id: int, move_number: int, move: Move) -> None:
    """Persist a single move to the database."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    cursor.execute(
        "INSERT INTO moves (solution_id, move_number, passenger, from_bank, to_bank) VALUES (?, ?, ?, ?, ?)",
        (
            solution_id,
            move_number,
            move.passenger.value if move.passenger else None,
            move.from_bank.value,
            move.to_bank.value
        )
    )
    
    conn.commit()
    conn.close()


def get_solution_history() -> List[dict]:
    """Retrieve all solutions from the database."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    cursor.execute(
        "SELECT id, timestamp, success, move_count, solution_data FROM solutions ORDER BY timestamp DESC"
    )
    
    results = []
    for row in cursor.fetchall():
        results.append({
            'id': row[0],
            'timestamp': row[1],
            'success': bool(row[2]),
            'move_count': row[3],
            'solution_data': json.loads(row[4])
        })
    
    conn.close()
    return results
