import sqlite3
from pathlib import Path

def init_database(db_path="sudoku.db"):
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    create_tables(cursor)
    conn.commit()
    conn.close()

def create_tables(cursor):
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS puzzles (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            grid TEXT NOT NULL,
            solved_grid TEXT,
            elapsed_ms INTEGER,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
