import sqlite3
from typing import Optional

DB_PATH = 'auth.db'


def store_refresh_token(token: str, user_id: int, expires_at: int) -> None:
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute(
        'INSERT INTO refresh_tokens (token, user_id, expires_at, revoked) VALUES (?, ?, ?, 0)',
        (token, user_id, expires_at)
    )
    conn.commit()
    conn.close()


def revoke_refresh_token(token: str) -> None:
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute('UPDATE refresh_tokens SET revoked = 1 WHERE token = ?', (token,))
    conn.commit()
    conn.close()


def is_refresh_token_revoked(token: str) -> bool:
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute('SELECT revoked FROM refresh_tokens WHERE token = ?', (token,))
    row = cur.fetchone()
    conn.close()
    if row is None:
        return True
    return row[0] == 1


def add_blacklisted_token(token: str) -> None:
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute('INSERT OR IGNORE INTO blacklisted_tokens (token) VALUES (?)', (token,))
    conn.commit()
    conn.close()


def is_token_blacklisted(token: str) -> bool:
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute('SELECT 1 FROM blacklisted_tokens WHERE token = ?', (token,))
    row = cur.fetchone()
    conn.close()
    return row is not None
