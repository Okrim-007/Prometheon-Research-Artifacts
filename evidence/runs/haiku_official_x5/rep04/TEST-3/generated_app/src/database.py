import sqlite3
import os
from datetime import datetime

class Database:
    def __init__(self, connection):
        self.connection = connection
    
    def execute(self, query, params=None):
        cursor = self.connection.cursor()
        if params:
            cursor.execute(query, params)
        else:
            cursor.execute(query)
        return cursor
    
    def commit(self):
        self.connection.commit()
    
    def close(self):
        self.connection.close()

def get_db_path():
    appdata = os.getenv('APPDATA')
    db_dir = os.path.join(appdata, 'Prometheon', 'Notes')
    os.makedirs(db_dir, exist_ok=True)
    return os.path.join(db_dir, 'notes.db')

def init_database():
    db_path = get_db_path()
    connection = sqlite3.connect(db_path)
    db = Database(connection)
    
    cursor = db.execute(
        "SELECT name FROM sqlite_master WHERE type='table' AND name='notes'"
    )
    
    if not cursor.fetchone():
        db.execute("""
            CREATE TABLE notes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                content TEXT NOT NULL,
                created_at TEXT NOT NULL,
                updated_at TEXT NOT NULL
            )
        """)
        db.commit()
    
    return db

def close_database(db):
    db.close()
