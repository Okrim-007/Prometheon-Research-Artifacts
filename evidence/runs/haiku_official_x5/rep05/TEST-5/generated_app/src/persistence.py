import sqlite3
import os
from datetime import datetime

class Database:
    def __init__(self, db_path='sudoku.db'):
        self.db_path = db_path
        self.init_db()

    def init_db(self):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS puzzles (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                grid TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS solve_sessions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                puzzle_id INTEGER NOT NULL,
                solution TEXT NOT NULL,
                steps INTEGER,
                duration_seconds REAL,
                solved_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (puzzle_id) REFERENCES puzzles(id)
            )
        ''')
        cursor.execute('CREATE INDEX IF NOT EXISTS idx_puzzle_id ON solve_sessions(puzzle_id)')
        conn.commit()
        conn.close()

    def save_puzzle(self, grid):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        grid_str = '|'.join(''.join(str(c) for c in row) for row in grid)
        cursor.execute('INSERT INTO puzzles (grid) VALUES (?)', (grid_str,))
        conn.commit()
        puzzle_id = cursor.lastrowid
        conn.close()
        return puzzle_id

    def load_puzzle(self, puzzle_id):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute('SELECT grid FROM puzzles WHERE id = ?', (puzzle_id,))
        result = cursor.fetchone()
        conn.close()
        if result:
            grid_str = result[0]
            rows = grid_str.split('|')
            return [[int(c) for c in row] for row in rows]
        return None

    def save_session(self, puzzle_id, solution, steps, duration):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        solution_str = '|'.join(''.join(str(c) for c in row) for row in solution)
        cursor.execute(
            'INSERT INTO solve_sessions (puzzle_id, solution, steps, duration_seconds) VALUES (?, ?, ?, ?)',
            (puzzle_id, solution_str, steps, duration)
        )
        conn.commit()
        conn.close()

    def get_history(self, limit=10):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute(
            'SELECT id, puzzle_id, steps, duration_seconds, solved_at FROM solve_sessions ORDER BY solved_at DESC LIMIT ?',
            (limit,)
        )
        results = cursor.fetchall()
        conn.close()
        return results

def init_db(db_path='sudoku.db'):
    return Database(db_path)

def save_puzzle(db, grid):
    return db.save_puzzle(grid)

def load_puzzle(db, puzzle_id):
    return db.load_puzzle(puzzle_id)

def save_session(db, puzzle_id, solution, steps, duration):
    db.save_session(puzzle_id, solution, steps, duration)

def get_history(db, limit=10):
    return db.get_history(limit)
