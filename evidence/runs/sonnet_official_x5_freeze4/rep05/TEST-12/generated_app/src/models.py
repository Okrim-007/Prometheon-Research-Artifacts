import sqlite3
from datetime import datetime
from typing import Optional, Dict, Any
from src.database import get_connection

class UserModel:
    """Data access layer for User entities."""
    
    @staticmethod
    def create(username: str, password_hash: str, salt: str) -> Optional[int]:
        """Create a new user."""
        try:
            conn = get_connection()
            cursor = conn.cursor()
            cursor.execute(
                'INSERT INTO users (username, password_hash, salt, created_at) VALUES (?, ?, ?, ?)',
                (username, password_hash, salt, datetime.utcnow().isoformat())
            )
            conn.commit()
            return cursor.lastrowid
        except sqlite3.IntegrityError:
            return None
    
    @staticmethod
    def get_by_username(username: str) -> Optional[Dict[str, Any]]:
        """Get user by username."""
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM users WHERE username = ?', (username,))
        row = cursor.fetchone()
        if row:
            return dict(row)
        return None
    
    @staticmethod
    def get_by_id(user_id: int) -> Optional[Dict[str, Any]]:
        """Get user by ID."""
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM users WHERE id = ?', (user_id,))
        row = cursor.fetchone()
        if row:
            return dict(row)
        return None

class RefreshTokenModel:
    """Data access layer for RefreshToken entities."""
    
    @staticmethod
    def create(user_id: int, token_hash: str, expires_at: datetime) -> Optional[int]:
        """Create a new refresh token."""
        try:
            conn = get_connection()
            cursor = conn.cursor()
            cursor.execute(
                'INSERT INTO refresh_tokens (user_id, token_hash, expires_at, created_at) VALUES (?, ?, ?, ?)',
                (user_id, token_hash, expires_at.isoformat(), datetime.utcnow().isoformat())
            )
            conn.commit()
            return cursor.lastrowid
        except sqlite3.IntegrityError:
            return None
    
    @staticmethod
    def get_by_token_hash(token_hash: str) -> Optional[Dict[str, Any]]:
        """Get refresh token by hash."""
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM refresh_tokens WHERE token_hash = ?', (token_hash,))
        row = cursor.fetchone()
        if row:
            return dict(row)
        return None
    
    @staticmethod
    def delete_by_token_hash(token_hash: str) -> bool:
        """Delete refresh token by hash."""
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute('DELETE FROM refresh_tokens WHERE token_hash = ?', (token_hash,))
        conn.commit()
        return cursor.rowcount > 0
    
    @staticmethod
    def delete_by_user_id(user_id: int) -> int:
        """Delete all refresh tokens for a user."""
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute('DELETE FROM refresh_tokens WHERE user_id = ?', (user_id,))
        conn.commit()
        return cursor.rowcount

class BlacklistedTokenModel:
    """Data access layer for BlacklistedToken entities."""
    
    @staticmethod
    def create(jti: str, expires_at: datetime) -> Optional[int]:
        """Add a token to the blacklist."""
        try:
            conn = get_connection()
            cursor = conn.cursor()
            cursor.execute(
                'INSERT INTO blacklisted_tokens (jti, expires_at, blacklisted_at) VALUES (?, ?, ?)',
                (jti, expires_at.isoformat(), datetime.utcnow().isoformat())
            )
            conn.commit()
            return cursor.lastrowid
        except sqlite3.IntegrityError:
            return None
    
    @staticmethod
    def is_blacklisted(jti: str) -> bool:
        """Check if a token is blacklisted."""
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT 1 FROM blacklisted_tokens WHERE jti = ?', (jti,))
        return cursor.fetchone() is not None
    
    @staticmethod
    def cleanup_expired() -> int:
        """Remove expired tokens from blacklist."""
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            'DELETE FROM blacklisted_tokens WHERE expires_at < ?',
            (datetime.utcnow().isoformat(),)
        )
        conn.commit()
        return cursor.rowcount
