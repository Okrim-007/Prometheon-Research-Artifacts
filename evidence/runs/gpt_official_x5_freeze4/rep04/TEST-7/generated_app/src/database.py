import sqlite3
from typing import Optional, Any
from src.models import APIData, UserSettings

DB_PATH = 'local_cache.db'


def init_db() -> None:
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute('''
        CREATE TABLE IF NOT EXISTS api_data (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            data TEXT NOT NULL
        )
    ''')
    c.execute('''
        CREATE TABLE IF NOT EXISTS user_settings (
            key TEXT PRIMARY KEY,
            value TEXT NOT NULL
        )
    ''')
    conn.commit()
    conn.close()


def store_api_data(api_data: APIData) -> None:
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute('DELETE FROM api_data')
    c.execute('INSERT INTO api_data (data) VALUES (?)', (api_data.data_json,))
    conn.commit()
    conn.close()


def get_api_data() -> Optional[APIData]:
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute('SELECT data FROM api_data LIMIT 1')
    row = c.fetchone()
    conn.close()
    if row is None:
        return None
    return APIData(row[0])


def store_user_settings(settings: UserSettings) -> None:
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    for key, value in settings.settings.items():
        c.execute('REPLACE INTO user_settings (key, value) VALUES (?, ?)', (key, value))
    conn.commit()
    conn.close()


def get_user_settings() -> UserSettings:
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute('SELECT key, value FROM user_settings')
    rows = c.fetchall()
    conn.close()
    settings_dict = {key: value for key, value in rows}
    return UserSettings(settings_dict)
