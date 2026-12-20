import sqlite3
import json
from datetime import datetime
from pathlib import Path

DB_PATH = Path.home() / '.prometheon' / 'app.db'

class Database:
    def __init__(self, db_path=DB_PATH):
        self.db_path = db_path
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        self.conn = None
        self.init_schema()
    
    def connect(self):
        if self.conn is None:
            self.conn = sqlite3.connect(str(self.db_path))
            self.conn.row_factory = sqlite3.Row
        return self.conn
    
    def init_schema(self):
        conn = self.connect()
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
                status_code INTEGER,
                fetched_at TEXT NOT NULL,
                FOREIGN KEY (source_id) REFERENCES APISource(id)
            )
        ''')
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS DisplayCache (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                source_id INTEGER NOT NULL,
                formatted_output TEXT NOT NULL,
                cached_at TEXT NOT NULL,
                FOREIGN KEY (source_id) REFERENCES APISource(id)
            )
        ''')
        
        conn.commit()
    
    def close(self):
        if self.conn:
            self.conn.close()
            self.conn = None
    
    def execute(self, query, params=None):
        conn = self.connect()
        cursor = conn.cursor()
        if params:
            cursor.execute(query, params)
        else:
            cursor.execute(query)
        conn.commit()
        return cursor
    
    def fetch_one(self, query, params=None):
        conn = self.connect()
        cursor = conn.cursor()
        if params:
            cursor.execute(query, params)
        else:
            cursor.execute(query)
        return cursor.fetchone()
    
    def fetch_all(self, query, params=None):
        conn = self.connect()
        cursor = conn.cursor()
        if params:
            cursor.execute(query, params)
        else:
            cursor.execute(query)
        return cursor.fetchall()

class APISource:
    @staticmethod
    def create(db, name, url):
        now = datetime.utcnow().isoformat()
        db.execute(
            'INSERT INTO APISource (name, url, created_at, updated_at) VALUES (?, ?, ?, ?)',
            (name, url, now, now)
        )
    
    @staticmethod
    def get_all(db):
        return db.fetch_all('SELECT * FROM APISource ORDER BY created_at DESC')
    
    @staticmethod
    def get_by_id(db, source_id):
        return db.fetch_one('SELECT * FROM APISource WHERE id = ?', (source_id,))
    
    @staticmethod
    def update(db, source_id, name=None, url=None):
        now = datetime.utcnow().isoformat()
        if name and url:
            db.execute(
                'UPDATE APISource SET name = ?, url = ?, updated_at = ? WHERE id = ?',
                (name, url, now, source_id)
            )
    
    @staticmethod
    def delete(db, source_id):
        db.execute('DELETE FROM APISource WHERE id = ?', (source_id,))
        db.execute('DELETE FROM FetchedData WHERE source_id = ?', (source_id,))
        db.execute('DELETE FROM DisplayCache WHERE source_id = ?', (source_id,))

class FetchedData:
    @staticmethod
    def create(db, source_id, response_data=None, error_message=None, status_code=None):
        now = datetime.utcnow().isoformat()
        db.execute(
            'INSERT INTO FetchedData (source_id, response_data, error_message, status_code, fetched_at) VALUES (?, ?, ?, ?, ?)',
            (source_id, response_data, error_message, status_code, now)
        )
    
    @staticmethod
    def get_latest(db, source_id):
        return db.fetch_one(
            'SELECT * FROM FetchedData WHERE source_id = ? ORDER BY fetched_at DESC LIMIT 1',
            (source_id,)
        )
    
    @staticmethod
    def get_all(db, source_id):
        return db.fetch_all(
            'SELECT * FROM FetchedData WHERE source_id = ? ORDER BY fetched_at DESC',
            (source_id,)
        )

class DisplayCache:
    @staticmethod
    def create(db, source_id, formatted_output):
        now = datetime.utcnow().isoformat()
        db.execute(
            'DELETE FROM DisplayCache WHERE source_id = ?',
            (source_id,)
        )
        db.execute(
            'INSERT INTO DisplayCache (source_id, formatted_output, cached_at) VALUES (?, ?, ?)',
            (source_id, formatted_output, now)
        )
    
    @staticmethod
    def get(db, source_id):
        return db.fetch_one(
            'SELECT * FROM DisplayCache WHERE source_id = ?',
            (source_id,)
        )
