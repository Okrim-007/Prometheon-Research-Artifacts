import sqlite3
from typing import Optional, Dict

DB_PATH = 'auth.db'


def get_user_by_username(username: str) -> Optional[Dict]:
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    cur = conn.cursor()
    cur.execute('SELECT * FROM users WHERE username = ?', (username,))
    row = cur.fetchone()
    conn.close()
    if row:
        return dict(row)
    return None


def create_user(username: str, password_hash: str) -> int:
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute('INSERT INTO users (username, password_hash) VALUES (?, ?)', (username, password_hash))
    conn.commit()
    user_id = cur.lastrowid
    conn.close()
    return user_id


def update_user(user_id: int, username: Optional[str] = None, password_hash: Optional[str] = None) -> bool:
    if username is None and password_hash is None:
        return False
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    fields = []
    params = []
    if username is not None:
        fields.append('username = ?')
        params.append(username)
    if password_hash is not None:
        fields.append('password_hash = ?')
        params.append(password_hash)
    params.append(user_id)
    sql = f'UPDATE users SET {", ".join(fields)} WHERE id = ?'
    cur.execute(sql, params)
    conn.commit()
    updated = cur.rowcount > 0
    conn.close()
    return updated
