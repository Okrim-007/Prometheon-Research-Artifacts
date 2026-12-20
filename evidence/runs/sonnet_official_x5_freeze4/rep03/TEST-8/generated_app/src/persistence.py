import sqlite3
import json
from typing import Optional
from datetime import datetime
from src.puzzle_state import PuzzleState
from src.solver import SolutionPath

def init_database(db_path: str):
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS solutions (
            solution_id INTEGER PRIMARY KEY AUTOINCREMENT,
            move_sequence TEXT NOT NULL,
            timestamp TEXT NOT NULL,
            success_flag INTEGER NOT NULL,
            final_state TEXT NOT NULL
        )
    ''')
    
    conn.commit()
    conn.close()

def persist_solution(db_path: str, solution: SolutionPath) -> int:
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    move_sequence = json.dumps([m.to_dict() for m in solution.moves])
    final_state = json.dumps(solution.final_state.to_dict())
    timestamp = datetime.now().isoformat()
    success_flag = 1 if solution.success else 0
    
    cursor.execute('''
        INSERT INTO solutions (move_sequence, timestamp, success_flag, final_state)
        VALUES (?, ?, ?, ?)
    ''', (move_sequence, timestamp, success_flag, final_state))
    
    solution_id = cursor.lastrowid
    conn.commit()
    conn.close()
    
    return solution_id

def load_solution(db_path: str, solution_id: int) -> Optional[SolutionPath]:
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    cursor.execute('''
        SELECT move_sequence, success_flag, final_state
        FROM solutions
        WHERE solution_id = ?
    ''', (solution_id,))
    
    row = cursor.fetchone()
    conn.close()
    
    if row is None:
        return None
    
    move_sequence_data = json.loads(row[0])
    success_flag = row[1] == 1
    final_state_data = json.loads(row[2])
    
    from src.puzzle_state import Move
    moves = [
        Move(
            passenger=m['passenger'],
            from_bank=m['from_bank'],
            to_bank=m['to_bank'],
            timestamp=m['timestamp']
        )
        for m in move_sequence_data
    ]
    
    final_state = PuzzleState(
        left_bank=set(final_state_data['left_bank']),
        right_bank=set(final_state_data['right_bank']),
        boat_position=final_state_data['boat_position']
    )
    
    return SolutionPath(
        moves=moves,
        final_state=final_state,
        success=success_flag
    )
