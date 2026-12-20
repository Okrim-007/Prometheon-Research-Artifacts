import sqlite3
from pathlib import Path
from datetime import datetime

def get_database_path():
    app_dir = Path.home() / 'AppData' / 'Local' / 'Prometheon' / 'Notes'
    app_dir.mkdir(parents=True, exist_ok=True)
    return app_dir / 'notes.db'

class Database:
    def __init__(self):
        self.path = get_database_path()
        self.connection = None
    
    def connect(self):
        self.connection = sqlite3.connect(str(self.path))
        self.connection.row_factory = sqlite3.Row
        return self.connection
    
    def close(self):
        if self.connection:
            self.connection.close()
    
    def execute(self, query, params=None):
        cursor = self.connection.cursor()
        if params:
            cursor.execute(query, params)
        else:
            cursor.execute(query)
        return cursor
    
    def commit(self):
        self.connection.commit()

def init_database(db):
    cursor = db.execute("""
        CREATE TABLE IF NOT EXISTS Note (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            content TEXT NOT NULL,
            created_at TEXT NOT NULL,
            updated_at TEXT NOT NULL
        )
    """)
    db.commit()
