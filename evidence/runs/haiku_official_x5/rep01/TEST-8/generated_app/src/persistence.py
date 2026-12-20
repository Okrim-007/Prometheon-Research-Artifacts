import sqlite3
import json
from typing import Optional, List
from src.puzzle import PuzzleState, Move, Solution, Side
from src.config import DB_PATH

class PersistenceLayer:
    def __init__(self, db_path: str = DB_PATH):
        self.db_path = db_path
        self.conn = None

    def connect(self):
        self.conn = sqlite3.connect(self.db_path)
        self.conn.row_factory = sqlite3.Row

    def close(self):
        if self.conn:
            self.conn.close()

    def init_database(self):
        if not self.conn:
            self.connect()
        cursor = self.conn.cursor()
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS puzzle_states (
                state_id INTEGER PRIMARY KEY AUTOINCREMENT,
                left_side TEXT NOT NULL,
                right_side TEXT NOT NULL,
                boat_location TEXT NOT NULL,
                parent_state_id INTEGER,
                move_description TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS solutions (
                solution_id INTEGER PRIMARY KEY AUTOINCREMENT,
                initial_state_id INTEGER NOT NULL,
                goal_state_id INTEGER NOT NULL,
                move_count INTEGER,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (initial_state_id) REFERENCES puzzle_states(state_id),
                FOREIGN KEY (goal_state_id) REFERENCES puzzle_states(state_id)
            )
        ''')
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS solution_moves (
                move_id INTEGER PRIMARY KEY AUTOINCREMENT,
                solution_id INTEGER NOT NULL,
                from_state_id INTEGER NOT NULL,
                to_state_id INTEGER NOT NULL,
                entities_moved TEXT NOT NULL,
                description TEXT,
                move_order INTEGER,
                FOREIGN KEY (solution_id) REFERENCES solutions(solution_id),
                FOREIGN KEY (from_state_id) REFERENCES puzzle_states(state_id),
                FOREIGN KEY (to_state_id) REFERENCES puzzle_states(state_id)
            )
        ''')
        
        self.conn.commit()

    def save_state(self, state: PuzzleState) -> int:
        if not self.conn:
            self.connect()
        cursor = self.conn.cursor()
        
        left_json = json.dumps(sorted(list(state.left_side)))
        right_json = json.dumps(sorted(list(state.right_side)))
        
        cursor.execute('''
            INSERT INTO puzzle_states (left_side, right_side, boat_location, parent_state_id, move_description)
            VALUES (?, ?, ?, ?, ?)
        ''', (left_json, right_json, state.boat_location.value, state.parent_state_id, state.move_description))
        
        self.conn.commit()
        return cursor.lastrowid

    def load_state(self, state_id: int) -> Optional[PuzzleState]:
        if not self.conn:
            self.connect()
        cursor = self.conn.cursor()
        
        cursor.execute('SELECT * FROM puzzle_states WHERE state_id = ?', (state_id,))
        row = cursor.fetchone()
        
        if not row:
            return None
        
        state = PuzzleState(
            state_id=row['state_id'],
            left_side=set(json.loads(row['left_side'])),
            right_side=set(json.loads(row['right_side'])),
            boat_location=Side(row['boat_location']),
            parent_state_id=row['parent_state_id'],
            move_description=row['move_description'] or ''
        )
        return state

    def save_solution(self, solution: Solution) -> int:
        if not self.conn:
            self.connect()
        cursor = self.conn.cursor()
        
        cursor.execute('''
            INSERT INTO solutions (initial_state_id, goal_state_id, move_count)
            VALUES (?, ?, ?)
        ''', (solution.initial_state_id, solution.goal_state_id, len(solution.moves)))
        
        solution_id = cursor.lastrowid
        
        for idx, move in enumerate(solution.moves):
            entities_json = json.dumps(move.entities_moved)
            cursor.execute('''
                INSERT INTO solution_moves (solution_id, from_state_id, to_state_id, entities_moved, description, move_order)
                VALUES (?, ?, ?, ?, ?, ?)
            ''', (solution_id, move.from_state_id, move.to_state_id, entities_json, move.description, idx))
        
        self.conn.commit()
        return solution_id

    def load_solution(self, solution_id: int) -> Optional[Solution]:
        if not self.conn:
            self.connect()
        cursor = self.conn.cursor()
        
        cursor.execute('SELECT * FROM solutions WHERE solution_id = ?', (solution_id,))
        sol_row = cursor.fetchone()
        
        if not sol_row:
            return None
        
        cursor.execute('SELECT * FROM solution_moves WHERE solution_id = ? ORDER BY move_order', (solution_id,))
        move_rows = cursor.fetchall()
        
        moves = []
        for move_row in move_rows:
            move = Move(
                from_state_id=move_row['from_state_id'],
                to_state_id=move_row['to_state_id'],
                entities_moved=json.loads(move_row['entities_moved']),
                description=move_row['description']
            )
            moves.append(move)
        
        solution = Solution(
            initial_state_id=sol_row['initial_state_id'],
            goal_state_id=sol_row['goal_state_id'],
            moves=moves
        )
        return solution

def init_database(db_path: str = DB_PATH):
    persistence = PersistenceLayer(db_path)
    persistence.connect()
    persistence.init_database()
    persistence.close()

def save_state(state: PuzzleState, db_path: str = DB_PATH) -> int:
    persistence = PersistenceLayer(db_path)
    persistence.connect()
    state_id = persistence.save_state(state)
    persistence.close()
    return state_id

def load_state(state_id: int, db_path: str = DB_PATH) -> Optional[PuzzleState]:
    persistence = PersistenceLayer(db_path)
    persistence.connect()
    state = persistence.load_state(state_id)
    persistence.close()
    return state

def save_solution(solution: Solution, db_path: str = DB_PATH) -> int:
    persistence = PersistenceLayer(db_path)
    persistence.connect()
    solution_id = persistence.save_solution(solution)
    persistence.close()
    return solution_id

def load_solution(solution_id: int, db_path: str = DB_PATH) -> Optional[Solution]:
    persistence = PersistenceLayer(db_path)
    persistence.connect()
    solution = persistence.load_solution(solution_id)
    persistence.close()
    return solution
