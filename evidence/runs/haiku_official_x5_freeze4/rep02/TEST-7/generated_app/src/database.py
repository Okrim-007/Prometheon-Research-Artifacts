import sqlite3
import json
from datetime import datetime
from pathlib import Path

class Database:
    def __init__(self, db_path="app.db"):
        self.db_path = db_path
        self.conn = None
        self.init_schema()
    
    def init_schema(self):
        self.conn = sqlite3.connect(self.db_path)
        cursor = self.conn.cursor()
        
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS APISource (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT UNIQUE NOT NULL,
                url TEXT NOT NULL,
                created_at TEXT NOT NULL
            )
        """)
        
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS FetchedData (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                source_id INTEGER NOT NULL,
                response_data TEXT,
                error_message TEXT,
                fetched_at TEXT NOT NULL,
                FOREIGN KEY (source_id) REFERENCES APISource(id)
            )
        """)
        
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS DisplayCache (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                source_id INTEGER NOT NULL,
                cached_output TEXT NOT NULL,
                last_rendered TEXT NOT NULL,
                FOREIGN KEY (source_id) REFERENCES APISource(id)
            )
        """)
        
        self.conn.commit()
    
    def add_api_source(self, name, url):
        cursor = self.conn.cursor()
        cursor.execute(
            "INSERT INTO APISource (name, url, created_at) VALUES (?, ?, ?)",
            (name, url, datetime.now().isoformat())
        )
        self.conn.commit()
        return cursor.lastrowid
    
    def get_api_source(self, source_id):
        cursor = self.conn.cursor()
        cursor.execute("SELECT id, name, url, created_at FROM APISource WHERE id = ?", (source_id,))
        row = cursor.fetchone()
        return row
    
    def list_api_sources(self):
        cursor = self.conn.cursor()
        cursor.execute("SELECT id, name, url, created_at FROM APISource ORDER BY created_at DESC")
        return cursor.fetchall()
    
    def update_api_source(self, source_id, name, url):
        cursor = self.conn.cursor()
        cursor.execute(
            "UPDATE APISource SET name = ?, url = ? WHERE id = ?",
            (name, url, source_id)
        )
        self.conn.commit()
    
    def delete_api_source(self, source_id):
        cursor = self.conn.cursor()
        cursor.execute("DELETE FROM FetchedData WHERE source_id = ?", (source_id,))
        cursor.execute("DELETE FROM DisplayCache WHERE source_id = ?", (source_id,))
        cursor.execute("DELETE FROM APISource WHERE id = ?", (source_id,))
        self.conn.commit()
    
    def add_fetched_data(self, source_id, response_data=None, error_message=None):
        cursor = self.conn.cursor()
        cursor.execute(
            "INSERT INTO FetchedData (source_id, response_data, error_message, fetched_at) VALUES (?, ?, ?, ?)",
            (source_id, response_data, error_message, datetime.now().isoformat())
        )
        self.conn.commit()
        return cursor.lastrowid
    
    def get_latest_fetched_data(self, source_id):
        cursor = self.conn.cursor()
        cursor.execute(
            "SELECT id, source_id, response_data, error_message, fetched_at FROM FetchedData WHERE source_id = ? ORDER BY fetched_at DESC LIMIT 1",
            (source_id,)
        )
        return cursor.fetchone()
    
    def cache_display(self, source_id, cached_output):
        cursor = self.conn.cursor()
        cursor.execute(
            "SELECT id FROM DisplayCache WHERE source_id = ?",
            (source_id,)
        )
        existing = cursor.fetchone()
        
        if existing:
            cursor.execute(
                "UPDATE DisplayCache SET cached_output = ?, last_rendered = ? WHERE source_id = ?",
                (cached_output, datetime.now().isoformat(), source_id)
            )
        else:
            cursor.execute(
                "INSERT INTO DisplayCache (source_id, cached_output, last_rendered) VALUES (?, ?, ?)",
                (source_id, cached_output, datetime.now().isoformat())
            )
        self.conn.commit()
    
    def get_cached_display(self, source_id):
        cursor = self.conn.cursor()
        cursor.execute(
            "SELECT cached_output, last_rendered FROM DisplayCache WHERE source_id = ?",
            (source_id,)
        )
        return cursor.fetchone()
    
    def clear_cache(self, source_id):
        cursor = self.conn.cursor()
        cursor.execute("DELETE FROM DisplayCache WHERE source_id = ?", (source_id,))
        self.conn.commit()
    
    def close(self):
        if self.conn:
            self.conn.close()
