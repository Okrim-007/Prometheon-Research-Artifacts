import sqlite3
import json
from datetime import datetime
from typing import Optional, List, Dict, Any

class Database:
    def __init__(self, db_path: str = "app.db"):
        self.db_path = db_path
        self.conn = None
        self.init_schema()
    
    def connect(self):
        self.conn = sqlite3.connect(self.db_path)
        self.conn.row_factory = sqlite3.Row
        return self.conn
    
    def close(self):
        if self.conn:
            self.conn.close()
    
    def init_schema(self):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS APISource (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL UNIQUE,
                url TEXT NOT NULL,
                created_at TEXT NOT NULL,
                updated_at TEXT NOT NULL
            )
        ''')
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS FetchedData (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                source_id INTEGER NOT NULL,
                response_data TEXT,
                error_message TEXT,
                fetched_at TEXT NOT NULL,
                FOREIGN KEY (source_id) REFERENCES APISource(id)
            )
        ''')
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS DisplayCache (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                source_id INTEGER NOT NULL,
                formatted_output TEXT NOT NULL,
                last_rendered TEXT NOT NULL,
                FOREIGN KEY (source_id) REFERENCES APISource(id)
            )
        ''')
        
        conn.commit()
        conn.close()
    
    def execute(self, query: str, params: tuple = ()):
        if not self.conn:
            self.connect()
        cursor = self.conn.cursor()
        cursor.execute(query, params)
        self.conn.commit()
        return cursor
    
    def fetch_one(self, query: str, params: tuple = ()):
        if not self.conn:
            self.connect()
        cursor = self.conn.cursor()
        cursor.execute(query, params)
        return cursor.fetchone()
    
    def fetch_all(self, query: str, params: tuple = ()):
        if not self.conn:
            self.connect()
        cursor = self.conn.cursor()
        cursor.execute(query, params)
        return cursor.fetchall()

class APISource:
    @staticmethod
    def create(db: Database, name: str, url: str) -> int:
        now = datetime.now().isoformat()
        cursor = db.execute(
            'INSERT INTO APISource (name, url, created_at, updated_at) VALUES (?, ?, ?, ?)',
            (name, url, now, now)
        )
        return cursor.lastrowid
    
    @staticmethod
    def get_by_id(db: Database, source_id: int) -> Optional[Dict[str, Any]]:
        row = db.fetch_one('SELECT * FROM APISource WHERE id = ?', (source_id,))
        return dict(row) if row else None
    
    @staticmethod
    def get_all(db: Database) -> List[Dict[str, Any]]:
        rows = db.fetch_all('SELECT * FROM APISource')
        return [dict(row) for row in rows]
    
    @staticmethod
    def update(db: Database, source_id: int, name: str, url: str):
        now = datetime.now().isoformat()
        db.execute(
            'UPDATE APISource SET name = ?, url = ?, updated_at = ? WHERE id = ?',
            (name, url, now, source_id)
        )
    
    @staticmethod
    def delete(db: Database, source_id: int):
        db.execute('DELETE FROM APISource WHERE id = ?', (source_id,))
        db.execute('DELETE FROM FetchedData WHERE source_id = ?', (source_id,))
        db.execute('DELETE FROM DisplayCache WHERE source_id = ?', (source_id,))

class FetchedData:
    @staticmethod
    def create(db: Database, source_id: int, response_data: Optional[str] = None, error_message: Optional[str] = None):
        now = datetime.now().isoformat()
        db.execute(
            'INSERT INTO FetchedData (source_id, response_data, error_message, fetched_at) VALUES (?, ?, ?, ?)',
            (source_id, response_data, error_message, now)
        )
    
    @staticmethod
    def get_latest(db: Database, source_id: int) -> Optional[Dict[str, Any]]:
        row = db.fetch_one(
            'SELECT * FROM FetchedData WHERE source_id = ? ORDER BY fetched_at DESC LIMIT 1',
            (source_id,)
        )
        return dict(row) if row else None
    
    @staticmethod
    def get_all(db: Database, source_id: int) -> List[Dict[str, Any]]:
        rows = db.fetch_all(
            'SELECT * FROM FetchedData WHERE source_id = ? ORDER BY fetched_at DESC',
            (source_id,)
        )
        return [dict(row) for row in rows]

class DisplayCache:
    @staticmethod
    def cache(db: Database, source_id: int, formatted_output: str):
        now = datetime.now().isoformat()
        existing = db.fetch_one('SELECT id FROM DisplayCache WHERE source_id = ?', (source_id,))
        if existing:
            db.execute(
                'UPDATE DisplayCache SET formatted_output = ?, last_rendered = ? WHERE source_id = ?',
                (formatted_output, now, source_id)
            )
        else:
            db.execute(
                'INSERT INTO DisplayCache (source_id, formatted_output, last_rendered) VALUES (?, ?, ?)',
                (source_id, formatted_output, now)
            )
    
    @staticmethod
    def get(db: Database, source_id: int) -> Optional[Dict[str, Any]]:
        row = db.fetch_one('SELECT * FROM DisplayCache WHERE source_id = ?', (source_id,))
        return dict(row) if row else None
    
    @staticmethod
    def clear(db: Database, source_id: int):
        db.execute('DELETE FROM DisplayCache WHERE source_id = ?', (source_id,))
