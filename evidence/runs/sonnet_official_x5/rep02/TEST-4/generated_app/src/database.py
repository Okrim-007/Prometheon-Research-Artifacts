import sqlite3
import os
from datetime import datetime
from typing import List, Tuple

DB_DIR = "data"
DB_FILE = os.path.join(DB_DIR, "textentries.db")

class Database:
    def __init__(self, db_path: str = DB_FILE):
        self.db_path = db_path
        os.makedirs(os.path.dirname(db_path), exist_ok=True)
        self.conn = sqlite3.connect(db_path, check_same_thread=False)
        self.cursor = self.conn.cursor()
    
    def close(self):
        self.conn.close()

def init_database(db_path: str = DB_FILE) -> Database:
    db = Database(db_path)
    db.cursor.execute("""
        CREATE TABLE IF NOT EXISTS TextEntry (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            content TEXT NOT NULL,
            timestamp TEXT NOT NULL
        )
    """)
    db.conn.commit()
    return db

def insert_text_entry(db: Database, content: str) -> int:
    timestamp = datetime.now().isoformat()
    db.cursor.execute(
        "INSERT INTO TextEntry (content, timestamp) VALUES (?, ?)",
        (content, timestamp)
    )
    db.conn.commit()
    return db.cursor.lastrowid

def get_all_text_entries(db: Database) -> List[Tuple[int, str, str]]:
    db.cursor.execute(
        "SELECT id, content, timestamp FROM TextEntry ORDER BY timestamp DESC"
    )
    return db.cursor.fetchall()
