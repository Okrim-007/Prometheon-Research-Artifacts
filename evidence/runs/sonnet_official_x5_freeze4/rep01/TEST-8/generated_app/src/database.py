"""SQLite persistence layer for puzzle state and move history."""
import sqlite3
import json
from datetime import datetime
from src.config import DATABASE_PATH
from src.puzzle_state import PuzzleState, Move


def get_connection() -> sqlite3.Connection:
    """Get a database connection."""
    return sqlite3.connect(DATABASE_PATH)


def init_database():
    """Initialize the database schema."""
    conn = get_connection()
    cursor = conn.cursor()
    
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS puzzle_runs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            start_time TEXT NOT NULL,
            end_time TEXT,
            success INTEGER NOT NULL DEFAULT 0,
            iterations INTEGER NOT NULL DEFAULT 0
        )
    """)
    
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS moves (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            run_id INTEGER NOT NULL,
            iteration INTEGER NOT NULL,
            state_before TEXT NOT NULL,
            move_description TEXT NOT NULL,
            state_after TEXT NOT NULL,
            timestamp TEXT NOT NULL,
            FOREIGN KEY (run_id) REFERENCES puzzle_runs(id)
        )
    """)
    
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS solution_traces (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            run_id INTEGER NOT NULL,
            full_trace TEXT NOT NULL,
            timestamp TEXT NOT NULL,
            FOREIGN KEY (run_id) REFERENCES puzzle_runs(id)
        )
    """)
    
    conn.commit()
    conn.close()


def persist_move(run_id: int, iteration: int, state_before: PuzzleState, move: Move, state_after: PuzzleState):
    """Persist a single move to the database."""
    conn = get_connection()
    cursor = conn.cursor()
    
    state_before_json = json.dumps({
        "farmer": state_before.farmer,
        "wolf": state_before.wolf,
        "goat": state_before.goat,
        "cabbage": state_before.cabbage
    })
    
    state_after_json = json.dumps({
        "farmer": state_after.farmer,
        "wolf": state_after.wolf,
        "goat": state_after.goat,
        "cabbage": state_after.cabbage
    })
    
    cursor.execute("""
        INSERT INTO moves (run_id, iteration, state_before, move_description, state_after, timestamp)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (run_id, iteration, state_before_json, str(move), state_after_json, datetime.now().isoformat()))
    
    conn.commit()
    conn.close()


def load_solution_history() -> list[dict]:
    """Load all solution traces from the database."""
    conn = get_connection()
    cursor = conn.cursor()
    
    cursor.execute("""
        SELECT run_id, full_trace, timestamp
        FROM solution_traces
        ORDER BY timestamp DESC
    """)
    
    results = []
    for row in cursor.fetchall():
        results.append({
            "run_id": row[0],
            "trace": json.loads(row[1]),
            "timestamp": row[2]
        })
    
    conn.close()
    return results
