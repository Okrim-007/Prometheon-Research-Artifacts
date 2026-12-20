import sqlite3
from datetime import datetime, timedelta
from src.database import get_db_connection
from src.config import REFRESH_TOKEN_EXPIRY_DAYS

class UserModel:
    @staticmethod
    def create(username: str, email: str, password_hash: str) -> int:
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute(
            'INSERT INTO users (username, email, password_hash) VALUES (?, ?, ?)',
            (username, email, password_hash)
        )
        conn.commit()
        user_id = cursor.lastrowid
        conn.close()
        return user_id
    
    @staticmethod
    def get_by_username(username: str) -> dict:
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM users WHERE username = ?', (username,))
        row = cursor.fetchone()
        conn.close()
        return dict(row) if row else None
    
    @staticmethod
    def get_by_email(email: str) -> dict:
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM users WHERE email = ?', (email,))
        row = cursor.fetchone()
        conn.close()
        return dict(row) if row else None
    
    @staticmethod
    def get_by_id(user_id: int) -> dict:
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM users WHERE id = ?', (user_id,))
        row = cursor.fetchone()
        conn.close()
        return dict(row) if row else None

class RefreshTokenModel:
    @staticmethod
    def create(user_id: int, token_hash: str) -> int:
        conn = get_db_connection()
        cursor = conn.cursor()
        expires_at = datetime.utcnow() + timedelta(days=REFRESH_TOKEN_EXPIRY_DAYS)
        cursor.execute(
            'INSERT INTO refresh_tokens (user_id, token_hash, expires_at) VALUES (?, ?, ?)',
            (user_id, token_hash, expires_at)
        )
        conn.commit()
        token_id = cursor.lastrowid
        conn.close()
        return token_id
    
    @staticmethod
    def get_by_hash(token_hash: str) -> dict:
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM refresh_tokens WHERE token_hash = ?', (token_hash,))
        row = cursor.fetchone()
        conn.close()
        return dict(row) if row else None
    
    @staticmethod
    def delete_by_hash(token_hash: str):
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute('DELETE FROM refresh_tokens WHERE token_hash = ?', (token_hash,))
        conn.commit()
        conn.close()
    
    @staticmethod
    def delete_by_user_id(user_id: int):
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute('DELETE FROM refresh_tokens WHERE user_id = ?', (user_id,))
        conn.commit()
        conn.close()

class TokenBlacklistModel:
    @staticmethod
    def add(token_hash: str, expires_at: datetime):
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute(
            'INSERT OR IGNORE INTO token_blacklist (token_hash, expires_at) VALUES (?, ?)',
            (token_hash, expires_at)
        )
        conn.commit()
        conn.close()
    
    @staticmethod
    def is_blacklisted(token_hash: str) -> bool:
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT 1 FROM token_blacklist WHERE token_hash = ?', (token_hash,))
        result = cursor.fetchone() is not None
        conn.close()
        return result

class SessionModel:
    @staticmethod
    def create(user_id: int, token_hash: str, ip_address: str = None, user_agent: str = None) -> int:
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute(
            'INSERT INTO sessions (user_id, token_hash, ip_address, user_agent) VALUES (?, ?, ?, ?)',
            (user_id, token_hash, ip_address, user_agent)
        )
        conn.commit()
        session_id = cursor.lastrowid
        conn.close()
        return session_id
    
    @staticmethod
    def get_by_user_id(user_id: int) -> list:
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM sessions WHERE user_id = ? ORDER BY created_at DESC', (user_id,))
        rows = cursor.fetchall()
        conn.close()
        return [dict(row) for row in rows]
    
    @staticmethod
    def delete_by_user_id(user_id: int):
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute('DELETE FROM sessions WHERE user_id = ?', (user_id,))
        conn.commit()
        conn.close()
