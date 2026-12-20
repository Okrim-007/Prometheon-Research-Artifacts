from datetime import datetime, timezone
from src.database import get_db_connection
from src.crypto import hash_password, hash_token

class User:
    def __init__(self, id, username, email, password_hash, created_at, updated_at):
        self.id = id
        self.username = username
        self.email = email
        self.password_hash = password_hash
        self.created_at = created_at
        self.updated_at = updated_at

class RefreshToken:
    def __init__(self, id, user_id, token_hash, expires_at, created_at, revoked_at=None):
        self.id = id
        self.user_id = user_id
        self.token_hash = token_hash
        self.expires_at = expires_at
        self.created_at = created_at
        self.revoked_at = revoked_at

class TokenBlacklist:
    def __init__(self, id, token_hash, expires_at, added_at):
        self.id = id
        self.token_hash = token_hash
        self.expires_at = expires_at
        self.added_at = added_at

class Session:
    def __init__(self, id, user_id, ip_address, created_at, last_activity, invalidated_at=None):
        self.id = id
        self.user_id = user_id
        self.ip_address = ip_address
        self.created_at = created_at
        self.last_activity = last_activity
        self.invalidated_at = invalidated_at

def create_user(username: str, email: str, password_hash: str) -> User:
    conn = get_db_connection()
    cursor = conn.cursor()
    now = datetime.now(timezone.utc).isoformat()
    cursor.execute(
        'INSERT INTO users (username, email, password_hash, created_at, updated_at) VALUES (?, ?, ?, ?, ?)',
        (username, email, password_hash, now, now)
    )
    conn.commit()
    user_id = cursor.lastrowid
    return User(user_id, username, email, password_hash, now, now)

def get_user_by_username(username: str) -> User:
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM users WHERE username = ?', (username,))
    row = cursor.fetchone()
    if row:
        return User(row['id'], row['username'], row['email'], row['password_hash'], row['created_at'], row['updated_at'])
    return None

def get_user_by_id(user_id: int) -> User:
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM users WHERE id = ?', (user_id,))
    row = cursor.fetchone()
    if row:
        return User(row['id'], row['username'], row['email'], row['password_hash'], row['created_at'], row['updated_at'])
    return None

def update_user(user_id: int, **kwargs) -> User:
    conn = get_db_connection()
    cursor = conn.cursor()
    now = datetime.now(timezone.utc).isoformat()
    updates = {k: v for k, v in kwargs.items() if k in ['username', 'email', 'password_hash']}
    updates['updated_at'] = now
    set_clause = ', '.join([f'{k} = ?' for k in updates.keys()])
    values = list(updates.values()) + [user_id]
    cursor.execute(f'UPDATE users SET {set_clause} WHERE id = ?', values)
    conn.commit()
    return get_user_by_id(user_id)

def create_refresh_token(user_id: int, token: str, expires_at: str) -> RefreshToken:
    conn = get_db_connection()
    cursor = conn.cursor()
    token_hash = hash_token(token)
    now = datetime.now(timezone.utc).isoformat()
    cursor.execute(
        'INSERT INTO refresh_tokens (user_id, token_hash, expires_at, created_at) VALUES (?, ?, ?, ?)',
        (user_id, token_hash, expires_at, now)
    )
    conn.commit()
    token_id = cursor.lastrowid
    return RefreshToken(token_id, user_id, token_hash, expires_at, now)

def get_refresh_token(token_hash: str) -> RefreshToken:
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM refresh_tokens WHERE token_hash = ? AND revoked_at IS NULL', (token_hash,))
    row = cursor.fetchone()
    if row:
        return RefreshToken(row['id'], row['user_id'], row['token_hash'], row['expires_at'], row['created_at'], row['revoked_at'])
    return None

def revoke_refresh_token(token_hash: str):
    conn = get_db_connection()
    cursor = conn.cursor()
    now = datetime.now(timezone.utc).isoformat()
    cursor.execute('UPDATE refresh_tokens SET revoked_at = ? WHERE token_hash = ?', (now, token_hash))
    conn.commit()

def add_to_blacklist(token_hash: str, expires_at: str):
    conn = get_db_connection()
    cursor = conn.cursor()
    now = datetime.now(timezone.utc).isoformat()
    cursor.execute(
        'INSERT INTO token_blacklist (token_hash, expires_at, added_at) VALUES (?, ?, ?)',
        (token_hash, expires_at, now)
    )
    conn.commit()

def is_token_blacklisted(token_hash: str) -> bool:
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM token_blacklist WHERE token_hash = ?', (token_hash,))
    return cursor.fetchone() is not None

def create_session(user_id: int, ip_address: str) -> Session:
    conn = get_db_connection()
    cursor = conn.cursor()
    now = datetime.now(timezone.utc).isoformat()
    cursor.execute(
        'INSERT INTO sessions (user_id, ip_address, created_at, last_activity) VALUES (?, ?, ?, ?)',
        (user_id, ip_address, now, now)
    )
    conn.commit()
    session_id = cursor.lastrowid
    return Session(session_id, user_id, ip_address, now, now)

def get_session(session_id: int) -> Session:
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM sessions WHERE id = ? AND invalidated_at IS NULL', (session_id,))
    row = cursor.fetchone()
    if row:
        return Session(row['id'], row['user_id'], row['ip_address'], row['created_at'], row['last_activity'], row['invalidated_at'])
    return None

def update_session_activity(session_id: int):
    conn = get_db_connection()
    cursor = conn.cursor()
    now = datetime.now(timezone.utc).isoformat()
    cursor.execute('UPDATE sessions SET last_activity = ? WHERE id = ?', (now, session_id))
    conn.commit()

def invalidate_session(session_id: int):
    conn = get_db_connection()
    cursor = conn.cursor()
    now = datetime.now(timezone.utc).isoformat()
    cursor.execute('UPDATE sessions SET invalidated_at = ? WHERE id = ?', (now, session_id))
    conn.commit()
