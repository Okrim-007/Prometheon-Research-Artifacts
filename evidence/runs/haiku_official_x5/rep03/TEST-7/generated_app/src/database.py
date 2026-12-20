import sqlite3
import json
from datetime import datetime
from pathlib import Path

class APISource:
    def __init__(self, id, name, url, method='GET', headers=None):
        self.id = id
        self.name = name
        self.url = url
        self.method = method
        self.headers = headers or {}

class FetchedData:
    def __init__(self, id, source_id, response_body, error_message, fetched_at):
        self.id = id
        self.source_id = source_id
        self.response_body = response_body
        self.error_message = error_message
        self.fetched_at = fetched_at

class DisplayCache:
    def __init__(self, id, source_id, rendered_text, cached_at):
        self.id = id
        self.source_id = source_id
        self.rendered_text = rendered_text
        self.cached_at = cached_at

class Database:
    def __init__(self, db_path=None):
        if db_path is None:
            db_path = Path.home() / 'prometheon_api.db'
        self.db_path = db_path
        self.conn = sqlite3.connect(str(db_path))
        self.conn.row_factory = sqlite3.Row
        init_schema(self.conn)

    def close(self):
        self.conn.close()

    def add_api_source(self, name, url, method='GET', headers=None):
        headers_json = json.dumps(headers or {})
        cursor = self.conn.cursor()
        cursor.execute(
            'INSERT INTO api_sources (name, url, method, headers) VALUES (?, ?, ?, ?)',
            (name, url, method, headers_json)
        )
        self.conn.commit()
        return cursor.lastrowid

    def get_api_source(self, source_id):
        cursor = self.conn.cursor()
        cursor.execute('SELECT * FROM api_sources WHERE id = ?', (source_id,))
        row = cursor.fetchone()
        if row:
            return APISource(row['id'], row['name'], row['url'], row['method'], json.loads(row['headers']))
        return None

    def list_api_sources(self):
        cursor = self.conn.cursor()
        cursor.execute('SELECT * FROM api_sources ORDER BY id')
        return [APISource(row['id'], row['name'], row['url'], row['method'], json.loads(row['headers'])) for row in cursor.fetchall()]

    def update_api_source(self, source_id, name=None, url=None, method=None, headers=None):
        cursor = self.conn.cursor()
        source = self.get_api_source(source_id)
        if not source:
            return False
        name = name or source.name
        url = url or source.url
        method = method or source.method
        headers_json = json.dumps(headers or source.headers)
        cursor.execute(
            'UPDATE api_sources SET name = ?, url = ?, method = ?, headers = ? WHERE id = ?',
            (name, url, method, headers_json, source_id)
        )
        self.conn.commit()
        return True

    def delete_api_source(self, source_id):
        cursor = self.conn.cursor()
        cursor.execute('DELETE FROM api_sources WHERE id = ?', (source_id,))
        self.conn.commit()

    def add_fetched_data(self, source_id, response_body=None, error_message=None):
        cursor = self.conn.cursor()
        fetched_at = datetime.utcnow().isoformat()
        cursor.execute(
            'INSERT INTO fetched_data (source_id, response_body, error_message, fetched_at) VALUES (?, ?, ?, ?)',
            (source_id, response_body, error_message, fetched_at)
        )
        self.conn.commit()
        return cursor.lastrowid

    def get_latest_fetched_data(self, source_id):
        cursor = self.conn.cursor()
        cursor.execute(
            'SELECT * FROM fetched_data WHERE source_id = ? ORDER BY fetched_at DESC LIMIT 1',
            (source_id,)
        )
        row = cursor.fetchone()
        if row:
            return FetchedData(row['id'], row['source_id'], row['response_body'], row['error_message'], row['fetched_at'])
        return None

    def add_display_cache(self, source_id, rendered_text):
        cursor = self.conn.cursor()
        cached_at = datetime.utcnow().isoformat()
        cursor.execute(
            'INSERT OR REPLACE INTO display_cache (source_id, rendered_text, cached_at) VALUES (?, ?, ?)',
            (source_id, rendered_text, cached_at)
        )
        self.conn.commit()

    def get_display_cache(self, source_id):
        cursor = self.conn.cursor()
        cursor.execute('SELECT * FROM display_cache WHERE source_id = ?', (source_id,))
        row = cursor.fetchone()
        if row:
            return DisplayCache(row['id'], row['source_id'], row['rendered_text'], row['cached_at'])
        return None

def init_schema(conn):
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS api_sources (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            url TEXT NOT NULL,
            method TEXT DEFAULT 'GET',
            headers TEXT DEFAULT '{}',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS fetched_data (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            source_id INTEGER NOT NULL,
            response_body TEXT,
            error_message TEXT,
            fetched_at TIMESTAMP NOT NULL,
            FOREIGN KEY (source_id) REFERENCES api_sources(id)
        )
    ''')
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS display_cache (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            source_id INTEGER NOT NULL UNIQUE,
            rendered_text TEXT NOT NULL,
            cached_at TIMESTAMP NOT NULL,
            FOREIGN KEY (source_id) REFERENCES api_sources(id)
        )
    ''')
    conn.commit()
