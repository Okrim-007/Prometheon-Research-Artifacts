import sqlite3
from pathlib import Path
from src.config import DB_PATH

def init_database():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS api_sources (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT UNIQUE NOT NULL,
            url TEXT NOT NULL,
            last_fetched INTEGER,
            created_at INTEGER NOT NULL
        )
    ''')
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS fetched_data (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            api_source_id INTEGER NOT NULL,
            response_body TEXT NOT NULL,
            fetched_at INTEGER NOT NULL,
            FOREIGN KEY (api_source_id) REFERENCES api_sources(id)
        )
    ''')
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS display_cache (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            api_source_id INTEGER NOT NULL,
            formatted_output TEXT NOT NULL,
            cached_at INTEGER NOT NULL,
            FOREIGN KEY (api_source_id) REFERENCES api_sources(id)
        )
    ''')
    conn.commit()
    conn.close()

def get_api_sources():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    cursor.execute('SELECT id, name, url, last_fetched FROM api_sources')
    rows = cursor.fetchall()
    conn.close()
    return [dict(row) for row in rows]

def insert_api_source(name, url):
    import time
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    try:
        cursor.execute(
            'INSERT INTO api_sources (name, url, created_at) VALUES (?, ?, ?)',
            (name, url, int(time.time()))
        )
        conn.commit()
        source_id = cursor.lastrowid
        conn.close()
        return source_id
    except sqlite3.IntegrityError:
        conn.close()
        return None

def insert_fetched_data(api_source_id, response_body):
    import time
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute(
        'INSERT INTO fetched_data (api_source_id, response_body, fetched_at) VALUES (?, ?, ?)',
        (api_source_id, response_body, int(time.time()))
    )
    conn.commit()
    conn.close()

def insert_display_cache(api_source_id, formatted_output):
    import time
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute(
        'DELETE FROM display_cache WHERE api_source_id = ?',
        (api_source_id,)
    )
    cursor.execute(
        'INSERT INTO display_cache (api_source_id, formatted_output, cached_at) VALUES (?, ?, ?)',
        (api_source_id, formatted_output, int(time.time()))
    )
    conn.commit()
    conn.close()

def get_latest_display_cache(api_source_id):
    conn = sqlite3.connect(DB_PATH)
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
    import time
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute(
        'UPDATE api_sources SET last_fetched = ? WHERE id = ?',
        (int(time.time()), api_source_id)
    )
    conn.commit()
    conn.close()
