"""SQLite persistence layer for puzzle state and move history."""
import sqlite3
import json
import os
from typing import List, Dict, Any, Optional
from contextlib import contextmanager
from src.config import DATABASE_PATH


def init_database():
    """Initialize database schema."""
    db_dir = os.path.dirname(DATABASE_PATH)
    if db_dir and not os.path.exists(db_dir):
        os.makedirs(db_dir, exist_ok=True)
    
    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()
    
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS solutions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT DEFAULT CURRENT_TIMESTAMP,
            initial_state TEXT,
            final_state TEXT,
            move_count INTEGER,
            success INTEGER,
            reasoning_trace TEXT
        )
    """)
    
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS moves (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            solution_id INTEGER,
            move_number INTEGER,
            from_pos TEXT,
            to_pos TEXT,
            piece TEXT,
            state_after TEXT,
            reasoning TEXT,
            FOREIGN KEY (solution_id) REFERENCES solutions(id)
        )
    """)
    
    conn.commit()
    conn.close()


@contextmanager
def get_connection():
    """Context manager for database connections."""
    conn = sqlite3.connect(DATABASE_PATH)
    conn.row_factory = sqlite3.Row
    try:
        yield conn
        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()


def persist_move(solution_id: int, move_number: int, move_data: Dict[str, Any]):
    """Persist a single move to database."""
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO moves (solution_id, move_number, from_pos, to_pos, piece, state_after, reasoning)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (
            solution_id,
            move_number,
            json.dumps(move_data.get('from_pos')),
            json.dumps(move_data.get('to_pos')),
            move_data.get('piece', ''),
            move_data.get('state_after', ''),
            move_data.get('reasoning', '')
        ))


def load_solution_history(limit: int = 10) -> List[Dict[str, Any]]:
    """Load recent solution history."""
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute("""
            SELECT id, timestamp, initial_state, final_state, move_count, success, reasoning_trace
            FROM solutions
            ORDER BY timestamp DESC
            LIMIT ?
        """, (limit,))
        
        rows = cursor.fetchall()
        return [dict(row) for row in rows]
