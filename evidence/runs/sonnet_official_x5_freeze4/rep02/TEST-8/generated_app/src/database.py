import sqlite3
from pathlib import Path
from typing import List, Optional
from datetime import datetime

from src.models import PuzzleState, Move, Solution


class DatabaseManager:
    """Manages SQLite database operations."""
    
    def __init__(self, db_path: Path):
        self.db_path = db_path
        self.conn: Optional[sqlite3.Connection] = None
        
    def connect(self):
        """Establish database connection."""
        self.conn = sqlite3.connect(str(self.db_path))
        self.conn.row_factory = sqlite3.Row
        
    def close(self):
        """Close database connection."""
        if self.conn:
            self.conn.close()
            
    def __enter__(self):
        self.connect()
        return self
        
    def __exit__(self, exc_type, exc_val, exc_tb):
        self.close()


def init_database(db_path: Path):
    """Initialize database schema."""
    conn = sqlite3.connect(str(db_path))
    cursor = conn.cursor()
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS solutions (
            solution_id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT NOT NULL,
            success INTEGER NOT NULL,
            total_moves INTEGER NOT NULL,
            initial_state TEXT NOT NULL,
            final_state TEXT NOT NULL
        )
    ''')
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS moves (
            move_id INTEGER PRIMARY KEY AUTOINCREMENT,
            solution_id INTEGER NOT NULL,
            move_number INTEGER NOT NULL,
            from_state TEXT NOT NULL,
            to_state TEXT NOT NULL,
            items_moved TEXT NOT NULL,
            timestamp TEXT NOT NULL,
            FOREIGN KEY (solution_id) REFERENCES solutions(solution_id)
        )
    ''')
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS puzzle_states (
            state_id INTEGER PRIMARY KEY AUTOINCREMENT,
            left_bank TEXT NOT NULL,
            right_bank TEXT NOT NULL,
            boat_position TEXT NOT NULL,
            timestamp TEXT NOT NULL
        )
    ''')
    
    conn.commit()
    conn.close()


def _serialize_state(state: PuzzleState) -> str:
    """Serialize puzzle state to string."""
    return f"{sorted(state.left_bank)}|{sorted(state.right_bank)}|{state.boat_position}"


def persist_move(db_manager: DatabaseManager, move: Move, solution_id: int) -> int:
    """Persist a move to the database."""
    cursor = db_manager.conn.cursor()
    cursor.execute('''
        INSERT INTO moves (solution_id, move_number, from_state, to_state, items_moved, timestamp)
        VALUES (?, ?, ?, ?, ?, ?)
    ''', (
        solution_id,
        move.move_number,
        _serialize_state(move.from_state),
        _serialize_state(move.to_state),
        ','.join(sorted(move.items_moved)),
        move.timestamp.isoformat()
    ))
    db_manager.conn.commit()
    return cursor.lastrowid


def persist_solution(db_manager: DatabaseManager, solution: Solution) -> int:
    """Persist a solution to the database."""
    cursor = db_manager.conn.cursor()
    cursor.execute('''
        INSERT INTO solutions (timestamp, success, total_moves, initial_state, final_state)
        VALUES (?, ?, ?, ?, ?)
    ''', (
        solution.timestamp.isoformat(),
        1 if solution.success else 0,
        solution.total_moves,
        _serialize_state(solution.initial_state),
        _serialize_state(solution.final_state)
    ))
    db_manager.conn.commit()
    solution_id = cursor.lastrowid
    
    for move in solution.moves:
        persist_move(db_manager, move, solution_id)
    
    return solution_id


def get_solution_history(db_manager: DatabaseManager, limit: int = 10) -> List[dict]:
    """Retrieve solution history from database."""
    cursor = db_manager.conn.cursor()
    cursor.execute('''
        SELECT solution_id, timestamp, success, total_moves, initial_state, final_state
        FROM solutions
        ORDER BY timestamp DESC
        LIMIT ?
    ''', (limit,))
    
    rows = cursor.fetchall()
    return [dict(row) for row in rows]
