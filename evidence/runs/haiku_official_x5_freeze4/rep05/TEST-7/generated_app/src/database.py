import sqlite3
import json
from datetime import datetime
from pathlib import Path

class Database:
    def __init__(self, db_path="api_cache.db"):
        self.db_path = db_path
        self.conn = None
        self.init_schema()
    
    def init_schema(self):
        self.conn = sqlite3.connect(self.db_path)
        cursor = self.conn.cursor()
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS api_sources (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT UNIQUE NOT NULL,
                url TEXT NOT NULL,
                created_at TEXT NOT NULL
            )
        ''')
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS fetched_data (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                source_id INTEGER NOT NULL,
                data TEXT NOT NULL,
                fetched_at TEXT NOT NULL,
                FOREIGN KEY (source_id) REFERENCES api_sources(id)
            )
        ''')
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS display_cache (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                source_id INTEGER NOT NULL,
                formatted_output TEXT NOT NULL,
                cached_at TEXT NOT NULL,
                FOREIGN KEY (source_id) REFERENCES api_sources(id)
            )
        ''')
        
        self.conn.commit()
    
    def close(self):
        if self.conn:
            self.conn.close()
    
    def add_api_source(self, name, url):
        cursor = self.conn.cursor()
        cursor.execute(
            'INSERT INTO api_sources (name, url, created_at) VALUES (?, ?, ?)',
            (name, url, datetime.now().isoformat())
        )
        self.conn.commit()
        return cursor.lastrowid
    
    def get_api_sources(self):
        cursor = self.conn.cursor()
        cursor.execute('SELECT id, name, url, created_at FROM api_sources')
        return cursor.fetchall()
    
    def get_api_source(self, source_id):
        cursor = self.conn.cursor()
        cursor.execute('SELECT id, name, url, created_at FROM api_sources WHERE id = ?', (source_id,))
        return cursor.fetchone()
    
    def update_api_source(self, source_id, name, url):
        cursor = self.conn.cursor()
        cursor.execute(
            'UPDATE api_sources SET name = ?, url = ? WHERE id = ?',
            (name, url, source_id)
        )
        self.conn.commit()
    
    def delete_api_source(self, source_id):
        cursor = self.conn.cursor()
        cursor.execute('DELETE FROM api_sources WHERE id = ?', (source_id,))
        self.conn.commit()
    
    def add_fetched_data(self, source_id, data):
        cursor = self.conn.cursor()
        cursor.execute(
            'INSERT INTO fetched_data (source_id, data, fetched_at) VALUES (?, ?, ?)',
            (source_id, json.dumps(data), datetime.now().isoformat())
        )
        self.conn.commit()
        return cursor.lastrowid
    
    def get_latest_fetched_data(self, source_id):
        cursor = self.conn.cursor()
        cursor.execute(
            'SELECT id, data, fetched_at FROM fetched_data WHERE source_id = ? ORDER BY fetched_at DESC LIMIT 1',
            (source_id,)
        )
        return cursor.fetchone()
    
    def cache_display(self, source_id, formatted_output):
        cursor = self.conn.cursor()
        cursor.execute(
            'DELETE FROM display_cache WHERE source_id = ?',
            (source_id,)
        )
        cursor.execute(
            'INSERT INTO display_cache (source_id, formatted_output, cached_at) VALUES (?, ?, ?)',
            (source_id, formatted_output, datetime.now().isoformat())
        )
        self.conn.commit()
    
    def get_cached_display(self, source_id):
        cursor = self.conn.cursor()
        cursor.execute(
            'SELECT formatted_output, cached_at FROM display_cache WHERE source_id = ?',
            (source_id,)
        )
        return cursor.fetchone()
