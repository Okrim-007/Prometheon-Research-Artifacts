import sqlite3
import json
from typing import Optional, List
from src.puzzle import PuzzleState, Move, Solution, Entity, Side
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
        """Initialize database schema."""
        if not self.conn:
            self.connect()
        
        cursor = self.conn.cursor()
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS puzzle_states (
                state_id INTEGER PRIMARY KEY AUTOINCREMENT,
                left_side TEXT NOT NULL,
                right_side TEXT NOT NULL,
                boat_side TEXT NOT NULL,
                parent_state_id INTEGER,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS solutions (
                solution_id INTEGER PRIMARY KEY AUTOINCREMENT,
                initial_state_id INTEGER NOT NULL,
                goal_state_id INTEGER NOT NULL,
                move_sequence TEXT NOT NULL,
                step_count INTEGER NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (initial_state_id) REFERENCES puzzle_states(state_id),
                FOREIGN KEY (goal_state_id) REFERENCES puzzle_states(state_id)
            )
        ''')
        
        self.conn.commit()
    
    def save_state(self, state: PuzzleState) -> int:
        """Save a puzzle state and return its ID."""
        if not self.conn:
            self.connect()
        
        cursor = self.conn.cursor()
        left_json = json.dumps([{'name': e.name, 'type': e.entity_type} for e in state.left_side])
        right_json = json.dumps([{'name': e.name, 'type': e.entity_type} for e in state.right_side])
        
        cursor.execute('''
            INSERT INTO puzzle_states (left_side, right_side, boat_side, parent_state_id)
            VALUES (?, ?, ?, ?)
        ''', (left_json, right_json, state.boat_side.value, state.parent_state_id if state.parent_state_id >= 0 else None))
        
        self.conn.commit()
        return cursor.lastrowid
    
    def load_state(self, state_id: int) -> Optional[PuzzleState]:
        """Load a puzzle state by ID."""
        if not self.conn:
            self.connect()
        
        cursor = self.conn.cursor()
        cursor.execute('SELECT * FROM puzzle_states WHERE state_id = ?', (state_id,))
        row = cursor.fetchone()
        
        if not row:
            return None
        
        left_data = json.loads(row['left_side'])
        right_data = json.loads(row['right_side'])
        
        left_set = frozenset(Entity(e['name'], e['type']) for e in left_data)
        right_set = frozenset(Entity(e['name'], e['type']) for e in right_data)
        boat_side = Side.LEFT if row['boat_side'] == 'left' else Side.RIGHT
        
        return PuzzleState(
            left_side=left_set,
            right_side=right_set,
            boat_side=boat_side,
            state_id=row['state_id'],
            parent_state_id=row['parent_state_id'] if row['parent_state_id'] else -1
        )
    
    def save_solution(self, solution: Solution, initial_state_id: int, goal_state_id: int) -> int:
        """Save a solution."""
        if not self.conn:
            self.connect()
        
        cursor = self.conn.cursor()
        move_data = []
        for move in solution.moves:
            move_data.append({
                'entities': [{'name': e.name, 'type': e.entity_type} for e in move.entities_moved],
                'from': move.from_side.value,
                'to': move.to_side.value
            })
        
        move_json = json.dumps(move_data)
        
        cursor.execute('''
            INSERT INTO solutions (initial_state_id, goal_state_id, move_sequence, step_count)
            VALUES (?, ?, ?, ?)
        ''', (initial_state_id, goal_state_id, move_json, solution.step_count))
        
        self.conn.commit()
        return cursor.lastrowid
    
    def load_solution(self, solution_id: int) -> Optional[Solution]:
        """Load a solution by ID."""
        if not self.conn:
            self.connect()
        
        cursor = self.conn.cursor()
        cursor.execute('SELECT * FROM solutions WHERE solution_id = ?', (solution_id,))
        row = cursor.fetchone()
        
        if not row:
            return None
        
        move_data = json.loads(row['move_sequence'])
        moves = []
        for m in move_data:
            entities = frozenset(Entity(e['name'], e['type']) for e in m['entities'])
            from_side = Side.LEFT if m['from'] == 'left' else Side.RIGHT
            to_side = Side.LEFT if m['to'] == 'left' else Side.RIGHT
            moves.append(Move(entities, from_side, to_side))
        
        return Solution(moves=moves, states=[], step_count=row['step_count'])

def init_database(db_path: str = DB_PATH):
    """Initialize database."""
    layer = PersistenceLayer(db_path)
    layer.init_database()
    layer.close()

def save_state(state: PuzzleState, db_path: str = DB_PATH) -> int:
    """Save state helper."""
    layer = PersistenceLayer(db_path)
    layer.connect()
    result = layer.save_state(state)
    layer.close()
    return result

def load_state(state_id: int, db_path: str = DB_PATH) -> Optional[PuzzleState]:
    """Load state helper."""
    layer = PersistenceLayer(db_path)
    layer.connect()
    result = layer.load_state(state_id)
    layer.close()
    return result

def save_solution(solution: Solution, initial_state_id: int, goal_state_id: int, db_path: str = DB_PATH) -> int:
    """Save solution helper."""
    layer = PersistenceLayer(db_path)
    layer.connect()
    result = layer.save_solution(solution, initial_state_id, goal_state_id)
    layer.close()
    return result

def load_solution(solution_id: int, db_path: str = DB_PATH) -> Optional[Solution]:
    """Load solution helper."""
    layer = PersistenceLayer(db_path)
    layer.connect()
    result = layer.load_solution(solution_id)
    layer.close()
    return result
