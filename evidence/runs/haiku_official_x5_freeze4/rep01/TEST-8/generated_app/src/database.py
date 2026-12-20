import sqlite3
import os
from typing import Optional, List, Tuple

class Database:
    def __init__(self, db_path: str = 'puzzle_solver.db'):
        self.db_path = db_path
        self.init_database()
    
    def get_connection(self):
        return sqlite3.connect(self.db_path)
    
    def init_database(self):
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS states (
                state_hash TEXT PRIMARY KEY,
                left_bank TEXT,
                right_bank TEXT,
                boat_location TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS moves (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                from_state_hash TEXT,
                to_state_hash TEXT,
                item_moved TEXT,
                solution_id INTEGER,
                FOREIGN KEY(from_state_hash) REFERENCES states(state_hash),
                FOREIGN KEY(to_state_hash) REFERENCES states(state_hash)
            )
        ''')
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS solutions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                initial_state_hash TEXT,
                goal_state_hash TEXT,
                move_count INTEGER,
                valid BOOLEAN,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY(initial_state_hash) REFERENCES states(state_hash),
                FOREIGN KEY(goal_state_hash) REFERENCES states(state_hash)
            )
        ''')
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS constraints (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT UNIQUE,
                description TEXT
            )
        ''')
        
        conn.commit()
        conn.close()
    
    def insert_state(self, state_hash: str, left_bank: str, right_bank: str, boat_location: str):
        conn = self.get_connection()
        cursor = conn.cursor()
        try:
            cursor.execute('''
                INSERT OR IGNORE INTO states (state_hash, left_bank, right_bank, boat_location)
                VALUES (?, ?, ?, ?)
            ''', (state_hash, left_bank, right_bank, boat_location))
            conn.commit()
        finally:
            conn.close()
    
    def insert_move(self, from_hash: str, to_hash: str, item: str, solution_id: Optional[int] = None):
        conn = self.get_connection()
        cursor = conn.cursor()
        try:
            cursor.execute('''
                INSERT INTO moves (from_state_hash, to_state_hash, item_moved, solution_id)
                VALUES (?, ?, ?, ?)
            ''', (from_hash, to_hash, item, solution_id))
            conn.commit()
        finally:
            conn.close()
    
    def insert_solution(self, initial_hash: str, goal_hash: str, move_count: int, valid: bool) -> int:
        conn = self.get_connection()
        cursor = conn.cursor()
        try:
            cursor.execute('''
                INSERT INTO solutions (initial_state_hash, goal_state_hash, move_count, valid)
                VALUES (?, ?, ?, ?)
            ''', (initial_hash, goal_hash, move_count, valid))
            conn.commit()
            return cursor.lastrowid
        finally:
            conn.close()
    
    def get_state(self, state_hash: str) -> Optional[Tuple]:
        conn = self.get_connection()
        cursor = conn.cursor()
        try:
            cursor.execute('SELECT * FROM states WHERE state_hash = ?', (state_hash,))
            return cursor.fetchone()
        finally:
            conn.close()

def init_database(db_path: str = 'puzzle_solver.db') -> Database:
    return Database(db_path)

def get_connection(db_path: str = 'puzzle_solver.db'):
    return sqlite3.connect(db_path)
