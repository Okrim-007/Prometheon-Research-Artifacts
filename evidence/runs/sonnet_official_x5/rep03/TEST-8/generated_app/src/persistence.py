"""SQLite database operations for puzzle states and solutions."""
import sqlite3
import json
from typing import List, Optional, Tuple
from datetime import datetime
from src.puzzle_state import PuzzleState, Move
from src.config import DATABASE_PATH


def init_database(db_path: str = DATABASE_PATH) -> None:
    """Initialize the database schema."""
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS puzzle_states (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            grid_json TEXT NOT NULL,
            metadata_json TEXT,
            created_at TEXT NOT NULL,
            updated_at TEXT NOT NULL
        )
    ''')
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS solutions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            puzzle_state_id INTEGER NOT NULL,
            moves_json TEXT NOT NULL,
            reasoning TEXT,
            is_valid BOOLEAN NOT NULL,
            created_at TEXT NOT NULL,
            FOREIGN KEY (puzzle_state_id) REFERENCES puzzle_states(id)
        )
    ''')
    
    cursor.execute('''
        CREATE INDEX IF NOT EXISTS idx_solutions_puzzle_state 
        ON solutions(puzzle_state_id)
    ''')
    
    conn.commit()
    conn.close()


def save_puzzle_state(state: PuzzleState, db_path: str = DATABASE_PATH) -> int:
    """Save a puzzle state to the database and return its ID."""
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    now = datetime.utcnow().isoformat()
    grid_json = json.dumps(state.grid)
    metadata_json = json.dumps(state.metadata)
    
    cursor.execute('''
        INSERT INTO puzzle_states (grid_json, metadata_json, created_at, updated_at)
        VALUES (?, ?, ?, ?)
    ''', (grid_json, metadata_json, now, now))
    
    puzzle_id = cursor.lastrowid
    conn.commit()
    conn.close()
    
    return puzzle_id


def save_solution(
    puzzle_state_id: int,
    moves: List[Move],
    reasoning: str,
    is_valid: bool,
    db_path: str = DATABASE_PATH
) -> int:
    """Save a solution to the database and return its ID."""
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    now = datetime.utcnow().isoformat()
    moves_json = json.dumps([m.to_dict() for m in moves])
    
    cursor.execute('''
        INSERT INTO solutions (puzzle_state_id, moves_json, reasoning, is_valid, created_at)
        VALUES (?, ?, ?, ?, ?)
    ''', (puzzle_state_id, moves_json, reasoning, is_valid, now))
    
    solution_id = cursor.lastrowid
    conn.commit()
    conn.close()
    
    return solution_id


def load_solutions(
    puzzle_state_id: Optional[int] = None,
    valid_only: bool = False,
    db_path: str = DATABASE_PATH
) -> List[Tuple[int, List[Move], str, bool, str]]:
    """Load solutions from the database.
    
    Returns list of tuples: (solution_id, moves, reasoning, is_valid, created_at)
    """
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    query = 'SELECT id, moves_json, reasoning, is_valid, created_at FROM solutions'
    params = []
    
    conditions = []
    if puzzle_state_id is not None:
        conditions.append('puzzle_state_id = ?')
        params.append(puzzle_state_id)
    
    if valid_only:
        conditions.append('is_valid = 1')
    
    if conditions:
        query += ' WHERE ' + ' AND '.join(conditions)
    
    query += ' ORDER BY created_at DESC'
    
    cursor.execute(query, params)
    rows = cursor.fetchall()
    conn.close()
    
    results = []
    for row in rows:
        solution_id, moves_json, reasoning, is_valid, created_at = row
        moves_data = json.loads(moves_json)
        moves = [Move.from_dict(m) for m in moves_data]
        results.append((solution_id, moves, reasoning or '', bool(is_valid), created_at))
    
    return results
