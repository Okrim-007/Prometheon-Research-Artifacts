"""Manages SQLite3 database for state and solution persistence."""

import sqlite3
import json
from typing import List, Tuple, Optional
from datetime import datetime
from src.puzzle_state import PuzzleState, Move, Entity, Bank
from src.config import DATABASE_PATH


class PersistenceManager:
    """Manages database operations for puzzle solver."""
    
    def __init__(self, db_path: str = DATABASE_PATH):
        self.db_path = db_path
        self._initialize_database()
    
    def _initialize_database(self) -> None:
        """Creates database tables if they don't exist."""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS solutions (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    timestamp TEXT NOT NULL,
                    num_moves INTEGER NOT NULL,
                    solution_data TEXT NOT NULL
                )
            """)
            
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS states (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    solution_id INTEGER,
                    step_number INTEGER NOT NULL,
                    state_data TEXT NOT NULL,
                    move_data TEXT,
                    FOREIGN KEY (solution_id) REFERENCES solutions(id)
                )
            """)
            
            conn.commit()
    
    def _serialize_state(self, state: PuzzleState) -> str:
        """Serializes a PuzzleState to JSON string."""
        return json.dumps({
            "left_bank": [e.value for e in state.left_bank],
            "right_bank": [e.value for e in state.right_bank],
            "farmer_position": state.farmer_position.value
        })
    
    def _deserialize_state(self, state_json: str) -> PuzzleState:
        """Deserializes a PuzzleState from JSON string."""
        data = json.loads(state_json)
        return PuzzleState(
            left_bank=frozenset(Entity(e) for e in data["left_bank"]),
            right_bank=frozenset(Entity(e) for e in data["right_bank"]),
            farmer_position=Bank(data["farmer_position"])
        )
    
    def _serialize_move(self, move: Move) -> str:
        """Serializes a Move to JSON string."""
        return json.dumps({
            "entity": move.entity.value if move.entity else None
        })
    
    def _deserialize_move(self, move_json: str) -> Move:
        """Deserializes a Move from JSON string."""
        data = json.loads(move_json)
        return Move(Entity(data["entity"]) if data["entity"] else None)
    
    def save_state(self, state: PuzzleState, solution_id: Optional[int] = None, 
                   step_number: int = 0, move: Optional[Move] = None) -> int:
        """Saves a single state to the database."""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute(
                "INSERT INTO states (solution_id, step_number, state_data, move_data) VALUES (?, ?, ?, ?)",
                (solution_id, step_number, self._serialize_state(state), 
                 self._serialize_move(move) if move else None)
            )
            conn.commit()
            return cursor.lastrowid
    
    def save_solution(self, solution_path: List[Tuple[Move, PuzzleState]]) -> int:
        """Saves a complete solution to the database."""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            
            # Save solution metadata
            timestamp = datetime.now().isoformat()
            num_moves = len(solution_path) - 1
            solution_data = json.dumps({"num_steps": len(solution_path)})
            
            cursor.execute(
                "INSERT INTO solutions (timestamp, num_moves, solution_data) VALUES (?, ?, ?)",
                (timestamp, num_moves, solution_data)
            )
            solution_id = cursor.lastrowid
            
            # Save each state in the solution
            for i, (move, state) in enumerate(solution_path):
                cursor.execute(
                    "INSERT INTO states (solution_id, step_number, state_data, move_data) VALUES (?, ?, ?, ?)",
                    (solution_id, i, self._serialize_state(state), 
                     self._serialize_move(move) if i > 0 else None)
                )
            
            conn.commit()
            return solution_id
    
    def load_solution(self, solution_id: int) -> Optional[List[Tuple[Move, PuzzleState]]]:
        """Loads a solution from the database."""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            
            cursor.execute(
                "SELECT step_number, state_data, move_data FROM states WHERE solution_id = ? ORDER BY step_number",
                (solution_id,)
            )
            
            rows = cursor.fetchall()
            if not rows:
                return None
            
            solution_path = []
            for step_number, state_data, move_data in rows:
                state = self._deserialize_state(state_data)
                move = self._deserialize_move(move_data) if move_data else Move(None)
                solution_path.append((move, state))
            
            return solution_path
