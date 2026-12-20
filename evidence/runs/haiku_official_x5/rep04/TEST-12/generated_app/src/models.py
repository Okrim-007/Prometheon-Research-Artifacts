import uuid
from datetime import datetime, timezone
from src.database import get_db_connection

class User:
    def __init__(self, id: str, username: str, password_hash: str, created_at: str):
        self.id = id
        self.username = username
        self.password_hash = password_hash
        self.created_at = created_at
    
    @staticmethod
    def create(username: str, password_hash: str) -> 'User':
        """Create and persist new user."""
        user_id = str(uuid.uuid4())
        created_at = datetime.now(timezone.utc).isoformat()
        conn = get_db_connection()
        try:
            cursor = conn.cursor()
            cursor.execute(
                'INSERT INTO users (id, username, password_hash, created_at) VALUES (?, ?, ?, ?)',
                (user_id, username, password_hash, created_at)
            )
            conn.commit()
        except Exception as e:
            conn.rollback()
            raise e
        return User(user_id, username, password_hash, created_at)
    
    @staticmethod
    def get_by_username(username: str) -> 'User':
        """Retrieve user by username."""
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM users WHERE username = ?', (username,))
        row = cursor.fetchone()
        if row:
            return User(row['id'], row['username'], row['password_hash'], row['created_at'])
        return None
    
    @staticmethod
    def get_by_id(user_id: str) -> 'User':
        """Retrieve user by ID."""
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM users WHERE id = ?', (user_id,))
        row = cursor.fetchone()
        if row:
            return User(row['id'], row['username'], row['password_hash'], row['created_at'])
        return None

class RefreshToken:
    def __init__(self, id: str, user_id: str, token_hash: str, expires_at: str, revoked: int, created_at: str):
        self.id = id
        self.user_id = user_id
        self.token_hash = token_hash
        self.expires_at = expires_at
        self.revoked = revoked
        self.created_at = created_at
    
    @staticmethod
    def create(user_id: str, token_hash: str, expires_at: str) -> 'RefreshToken':
        """Create and persist refresh token."""
        token_id = str(uuid.uuid4())
        created_at = datetime.now(timezone.utc).isoformat()
        conn = get_db_connection()
        try:
            cursor = conn.cursor()
            cursor.execute(
                'INSERT INTO refresh_tokens (id, user_id, token_hash, expires_at, revoked, created_at) VALUES (?, ?, ?, ?, ?, ?)',
                (token_id, user_id, token_hash, expires_at, 0, created_at)
            )
            conn.commit()
        except Exception as e:
            conn.rollback()
            raise e
        return RefreshToken(token_id, user_id, token_hash, expires_at, 0, created_at)
    
    @staticmethod
    def get_by_hash(token_hash: str) -> 'RefreshToken':
        """Retrieve refresh token by hash."""
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM refresh_tokens WHERE token_hash = ?', (token_hash,))
        row = cursor.fetchone()
        if row:
            return RefreshToken(row['id'], row['user_id'], row['token_hash'], row['expires_at'], row['revoked'], row['created_at'])
        return None
    
    def revoke(self):
        """Mark token as revoked."""
        conn = get_db_connection()
        try:
            cursor = conn.cursor()
            cursor.execute('UPDATE refresh_tokens SET revoked = 1 WHERE id = ?', (self.id,))
            conn.commit()
            self.revoked = 1
        except Exception as e:
            conn.rollback()
            raise e

class TokenBlacklist:
    def __init__(self, id: str, token_hash: str, expires_at: str, created_at: str):
        self.id = id
        self.token_hash = token_hash
        self.expires_at = expires_at
        self.created_at = created_at
    
    @staticmethod
    def create(token_hash: str, expires_at: str) -> 'TokenBlacklist':
        """Create and persist blacklist entry."""
        entry_id = str(uuid.uuid4())
        created_at = datetime.now(timezone.utc).isoformat()
        conn = get_db_connection()
        try:
            cursor = conn.cursor()
            cursor.execute(
                'INSERT INTO token_blacklist (id, token_hash, expires_at, created_at) VALUES (?, ?, ?, ?)',
                (entry_id, token_hash, expires_at, created_at)
            )
            conn.commit()
        except Exception as e:
            conn.rollback()
            raise e
        return TokenBlacklist(entry_id, token_hash, expires_at, created_at)
    
    @staticmethod
    def is_blacklisted(token_hash: str) -> bool:
        """Check if token is blacklisted."""
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM token_blacklist WHERE token_hash = ?', (token_hash,))
        return cursor.fetchone() is not None

class Session:
    def __init__(self, id: str, user_id: str, token_hash: str, created_at: str):
        self.id = id
        self.user_id = user_id
        self.token_hash = token_hash
        self.created_at = created_at
    
    @staticmethod
    def create(user_id: str, token_hash: str) -> 'Session':
        """Create and persist session."""
        session_id = str(uuid.uuid4())
        created_at = datetime.now(timezone.utc).isoformat()
        conn = get_db_connection()
        try:
            cursor = conn.cursor()
            cursor.execute(
                'INSERT INTO sessions (id, user_id, token_hash, created_at) VALUES (?, ?, ?, ?)',
                (session_id, user_id, token_hash, created_at)
            )
            conn.commit()
        except Exception as e:
            conn.rollback()
            raise e
        return Session(session_id, user_id, token_hash, created_at)
