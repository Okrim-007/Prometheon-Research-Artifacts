import sqlite3
import json
from datetime import datetime
from pathlib import Path

class Database:
    def __init__(self, db_path='app.db'):
        self.db_path = db_path
        self.conn = None
        self.init_schema()
    
    def init_schema(self):
        self.conn = sqlite3.connect(self.db_path)
        cursor = self.conn.cursor()
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS APISource (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT UNIQUE NOT NULL,
                url TEXT NOT NULL,
                created_at TEXT NOT NULL
            )
        ''')
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS FetchedData (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                source_id INTEGER NOT NULL,
                response_body TEXT,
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
        
        self.conn.commit()
    
    def add_source(self, name, url):
        cursor = self.conn.cursor()
        cursor.execute(
            'INSERT INTO APISource (name, url, created_at) VALUES (?, ?, ?)',
            (name, url, datetime.now().isoformat())
        )
        self.conn.commit()
        return cursor.lastrowid
    
    def get_source(self, source_id):
        cursor = self.conn.cursor()
        cursor.execute('SELECT id, name, url, created_at FROM APISource WHERE id = ?', (source_id,))
        row = cursor.fetchone()
        if row:
            return {'id': row[0], 'name': row[1], 'url': row[2], 'created_at': row[3]}
        return None
    
    def list_sources(self):
        cursor = self.conn.cursor()
        cursor.execute('SELECT id, name, url, created_at FROM APISource ORDER BY created_at DESC')
        rows = cursor.fetchall()
        return [{'id': row[0], 'name': row[1], 'url': row[2], 'created_at': row[3]} for row in rows]
    
    def update_source(self, source_id, name=None, url=None):
        cursor = self.conn.cursor()
        if name:
            cursor.execute('UPDATE APISource SET name = ? WHERE id = ?', (name, source_id))
        if url:
            cursor.execute('UPDATE APISource SET url = ? WHERE id = ?', (url, source_id))
        self.conn.commit()
    
    def delete_source(self, source_id):
        cursor = self.conn.cursor()
        cursor.execute('DELETE FROM FetchedData WHERE source_id = ?', (source_id,))
        cursor.execute('DELETE FROM DisplayCache WHERE source_id = ?', (source_id,))
        cursor.execute('DELETE FROM APISource WHERE id = ?', (source_id,))
        self.conn.commit()
    
    def add_fetch_record(self, source_id, response_body=None, error_message=None, status_code=None):
        cursor = self.conn.cursor()
        cursor.execute(
            'INSERT INTO FetchedData (source_id, response_body, error_message, status_code, fetched_at) VALUES (?, ?, ?, ?, ?)',
            (source_id, response_body, error_message, status_code, datetime.now().isoformat())
        )
        self.conn.commit()
        return cursor.lastrowid
    
    def get_latest_fetch(self, source_id):
        cursor = self.conn.cursor()
        cursor.execute(
            'SELECT id, response_body, error_message, status_code, fetched_at FROM FetchedData WHERE source_id = ? ORDER BY fetched_at DESC LIMIT 1',
            (source_id,)
        )
        row = cursor.fetchone()
        if row:
            return {'id': row[0], 'response_body': row[1], 'error_message': row[2], 'status_code': row[3], 'fetched_at': row[4]}
        return None
    
    def cache_display(self, source_id, formatted_output):
        cursor = self.conn.cursor()
        cursor.execute('DELETE FROM DisplayCache WHERE source_id = ?', (source_id,))
        cursor.execute(
            'INSERT INTO DisplayCache (source_id, formatted_output, cached_at) VALUES (?, ?, ?)',
            (source_id, formatted_output, datetime.now().isoformat())
        )
        self.conn.commit()
    
    def get_cached_display(self, source_id):
        cursor = self.conn.cursor()
        cursor.execute('SELECT formatted_output, cached_at FROM DisplayCache WHERE source_id = ?', (source_id,))
        row = cursor.fetchone()
        if row:
            return {'formatted_output': row[0], 'cached_at': row[1]}
        return None
    
    def close(self):
        if self.conn:
            self.conn.close()
