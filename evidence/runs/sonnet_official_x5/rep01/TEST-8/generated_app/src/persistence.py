"""SQLite database operations for puzzle states and solutions."""
import sqlite3
import json
from typing import List, Optional, Tuple
from datetime import datetime
from src.puzzle_state import PuzzleState, Move


def init_database(db_path: str) -> None:
    """Initialize the database schema."""
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    # Puzzle states table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS puzzle_states (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            puzzle_type TEXT NOT NULL,
            state_json TEXT NOT NULL,
            created_at TEXT NOT NULL
        )
    ''')
    
    # Solutions table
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
    
    conn.commit()
    conn.close()


def save_puzzle_state(db_path: str, state: PuzzleState) -> int:
    """Save a puzzle state to the database.
    
    Returns:
        The ID of the saved puzzle state
    """
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    cursor.execute(
        'INSERT INTO puzzle_states (puzzle_type, state_json, created_at) VALUES (?, ?, ?)',
        (state.puzzle_type, state.to_json(), datetime.now().isoformat())
    )
    
    puzzle_id = cursor.lastrowid
    conn.commit()
    conn.close()
    
    return puzzle_id


def save_solution(
    db_path: str,
    puzzle_state_id: int,
    moves: List[Move],
    reasoning: str,
    is_valid: bool
) -> int:
    """Save a solution to the database.
    
    Returns:
        The ID of the saved solution
    """
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    moves_json = json.dumps([move.to_dict() for move in moves])
    
    cursor.execute(
        '''INSERT INTO solutions 
           (puzzle_state_id, moves_json, reasoning, is_valid, created_at) 
           VALUES (?, ?, ?, ?, ?)''',
        (puzzle_state_id, moves_json, reasoning, is_valid, datetime.now().isoformat())
    )
    
    solution_id = cursor.lastrowid
    conn.commit()
    conn.close()
    
    return solution_id


def load_solutions(
    db_path: str,
    puzzle_state_id: Optional[int] = None
) -> List[Tuple[int, List[Move], str, bool, str]]:
    """Load solutions from the database.
    
    Args:
        db_path: Path to database file
        puzzle_state_id: Optional filter by puzzle state ID
    
    Returns:
        List of tuples: (solution_id, moves, reasoning, is_valid, created_at)
    """
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    if puzzle_state_id is not None:
        cursor.execute(
            '''SELECT id, moves_json, reasoning, is_valid, created_at 
               FROM solutions WHERE puzzle_state_id = ? 
               ORDER BY created_at DESC''',
            (puzzle_state_id,)
        )
    else:
        cursor.execute(
            '''SELECT id, moves_json, reasoning, is_valid, created_at 
               FROM solutions ORDER BY created_at DESC'''
        )
    
    results = []
    for row in cursor.fetchall():
        solution_id, moves_json, reasoning, is_valid, created_at = row
        moves_data = json.loads(moves_json)
        moves = [Move.from_dict(m) for m in moves_data]
        results.append((solution_id, moves, reasoning, bool(is_valid), created_at))
    
    conn.close()
    return results
