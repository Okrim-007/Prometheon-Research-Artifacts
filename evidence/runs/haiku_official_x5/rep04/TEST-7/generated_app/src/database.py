import sqlite3
from pathlib import Path
from datetime import datetime

def get_db_path():
    db_dir = Path.home() / '.prometheon'
    db_dir.mkdir(exist_ok=True)
    return db_dir / 'api_cache.db'

def init_database():
    db_path = get_db_path()
    conn = sqlite3.connect(str(db_path))
    cursor = conn.cursor()
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS api_sources (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT UNIQUE NOT NULL,
            url TEXT NOT NULL,
            fetch_interval_seconds INTEGER DEFAULT 300,
            last_fetched TEXT,
            created_at TEXT DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS fetched_data (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            api_source_id INTEGER NOT NULL,
            response_json TEXT NOT NULL,
            fetched_at TEXT DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (api_source_id) REFERENCES api_sources(id)
        )
    ''')
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS display_cache (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            api_source_id INTEGER NOT NULL,
            formatted_output TEXT NOT NULL,
            cached_at TEXT DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (api_source_id) REFERENCES api_sources(id)
        )
    ''')
    
    conn.commit()
    conn.close()

def get_api_sources():
    db_path = get_db_path()
    conn = sqlite3.connect(str(db_path))
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM api_sources')
    rows = cursor.fetchall()
    conn.close()
    return [dict(row) for row in rows]

def insert_api_source(name, url, fetch_interval_seconds=300):
    db_path = get_db_path()
    conn = sqlite3.connect(str(db_path))
    cursor = conn.cursor()
    cursor.execute(
        'INSERT OR REPLACE INTO api_sources (name, url, fetch_interval_seconds) VALUES (?, ?, ?)',
        (name, url, fetch_interval_seconds)
    )
    conn.commit()
    conn.close()

def insert_fetched_data(api_source_id, response_json):
    db_path = get_db_path()
    conn = sqlite3.connect(str(db_path))
    cursor = conn.cursor()
    cursor.execute(
        'INSERT INTO fetched_data (api_source_id, response_json) VALUES (?, ?)',
        (api_source_id, response_json)
    )
    conn.commit()
    conn.close()

def insert_display_cache(api_source_id, formatted_output):
    db_path = get_db_path()
    conn = sqlite3.connect(str(db_path))
    cursor = conn.cursor()
    cursor.execute(
        'DELETE FROM display_cache WHERE api_source_id = ?',
        (api_source_id,)
    )
    cursor.execute(
        'INSERT INTO display_cache (api_source_id, formatted_output) VALUES (?, ?)',
        (api_source_id, formatted_output)
    )
    conn.commit()
    conn.close()

def get_latest_display_cache(api_source_id):
    db_path = get_db_path()
    conn = sqlite3.connect(str(db_path))
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    cursor.execute(
        'SELECT formatted_output, cached_at FROM display_cache WHERE api_source_id = ? ORDER BY cached_at DESC LIMIT 1',
        (api_source_id,)
    )
    row = cursor.fetchone()
    conn.close()
    return dict(row) if row else None

def update_api_source_last_fetched(api_source_id):
    db_path = get_db_path()
    conn = sqlite3.connect(str(db_path))
    cursor = conn.cursor()
    cursor.execute(
        'UPDATE api_sources SET last_fetched = CURRENT_TIMESTAMP WHERE id = ?',
        (api_source_id,)
    )
    conn.commit()
    conn.close()
