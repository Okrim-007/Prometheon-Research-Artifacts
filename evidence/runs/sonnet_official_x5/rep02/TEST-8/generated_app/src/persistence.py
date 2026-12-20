import sqlite3
import json
from datetime import datetime
from typing import List, Dict, Any
from src.puzzle_state import PuzzleState, Move
from src.solver import SolutionPath

def init_database(db_path: str):
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS solutions (
            solution_id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT NOT NULL,
            moves_json TEXT NOT NULL,
            final_state_json TEXT NOT NULL,
            success_flag INTEGER NOT NULL,
            iterations INTEGER NOT NULL
        )
    ''')
    
    conn.commit()
    conn.close()

def persist_solution(db_path: str, solution: SolutionPath):
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    moves_data = [
        {"passenger": m.passenger, "direction": m.direction}
        for m in solution.moves
    ]
    
    final_state_data = solution.states[-1].to_dict() if solution.states else {}
    
    cursor.execute('''
        INSERT INTO solutions (timestamp, moves_json, final_state_json, success_flag, iterations)
        VALUES (?, ?, ?, ?, ?)
    ''', (
        datetime.now().isoformat(),
        json.dumps(moves_data),
        json.dumps(final_state_data),
        1 if solution.success else 0,
        solution.iterations
    ))
    
    conn.commit()
    conn.close()

def load_solution_history(db_path: str, limit: int = 10) -> List[Dict[str, Any]]:
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    cursor.execute('''
        SELECT solution_id, timestamp, moves_json, final_state_json, success_flag, iterations
        FROM solutions
        ORDER BY solution_id DESC
        LIMIT ?
    ''', (limit,))
    
    rows = cursor.fetchall()
    conn.close()
    
    history = []
    for row in rows:
        history.append({
            "solution_id": row[0],
            "timestamp": row[1],
            "moves": json.loads(row[2]),
            "final_state": json.loads(row[3]),
            "success": bool(row[4]),
            "iterations": row[5]
        })
    
    return history