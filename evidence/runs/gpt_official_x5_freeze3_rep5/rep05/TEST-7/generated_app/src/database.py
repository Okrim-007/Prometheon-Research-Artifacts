import sqlite3
import datetime
import threading

DB_PATH = "app_data.db"

_db_lock = threading.Lock()


def init_db():
    with _db_lock, sqlite3.connect(DB_PATH) as conn:
        c = conn.cursor()
        c.execute('''
            CREATE TABLE IF NOT EXISTS api_data (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                data TEXT NOT NULL,
                fetched_at TEXT NOT NULL
            )
        ''')
        c.execute('''
            CREATE TABLE IF NOT EXISTS user_settings (
                key TEXT PRIMARY KEY,
                value TEXT NOT NULL
            )
        ''')
        conn.commit()


def save_api_data(data):
    """Save API data as JSON string with current timestamp."""
    fetched_at = datetime.datetime.utcnow().isoformat() + 'Z'
    import json
    data_str = json.dumps(data)
    with _db_lock, sqlite3.connect(DB_PATH) as conn:
        c = conn.cursor()
        c.execute('INSERT INTO api_data (data, fetched_at) VALUES (?, ?)', (data_str, fetched_at))
        conn.commit()


def load_api_data():
    """Load the most recent API data from the database."""
    with _db_lock, sqlite3.connect(DB_PATH) as conn:
        c = conn.cursor()
        c.execute('SELECT data, fetched_at FROM api_data ORDER BY fetched_at DESC LIMIT 1')
        row = c.fetchone()
        if row is None:
            return None, None
        import json
        data = json.loads(row[0])
        fetched_at = row[1]
        return data, fetched_at


def save_user_settings(settings):
    """Save user settings dict to the database."""
    with _db_lock, sqlite3.connect(DB_PATH) as conn:
        c = conn.cursor()
        for key, value in settings.items():
            c.execute('REPLACE INTO user_settings (key, value) VALUES (?, ?)', (key, str(value)))
        conn.commit()


def load_user_settings():
    """Load user settings from the database as a dict."""
    with _db_lock, sqlite3.connect(DB_PATH) as conn:
        c = conn.cursor()
        c.execute('SELECT key, value FROM user_settings')
        rows = c.fetchall()
        settings = {key: value for key, value in rows}
        return settings
