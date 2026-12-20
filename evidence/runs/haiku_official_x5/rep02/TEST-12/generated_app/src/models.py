import sqlite3
import datetime
import hashlib
from src.database import get_db_connection

class UserModel:
    @staticmethod
    def create(username, email, password_hash):
        conn = get_db_connection()
        cursor = conn.cursor()
        try:
            cursor.execute(
                'INSERT INTO users (username, email, password_hash) VALUES (?, ?, ?)',
                (username, email, password_hash)
            )
            conn.commit()
            user_id = cursor.lastrowid
            return user_id
        except sqlite3.IntegrityError:
            return None
        finally:
            conn.close()
    
    @staticmethod
    def get_by_username(username):
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM users WHERE username = ?', (username,))
        row = cursor.fetchone()
        conn.close()
        return dict(row) if row else None
    
    @staticmethod
    def get_by_id(user_id):
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM users WHERE id = ?', (user_id,))
        row = cursor.fetchone()
        conn.close()
        return dict(row) if row else None

class RefreshTokenModel:
    @staticmethod
    def create(user_id, token_hash, expires_at):
        conn = get_db_connection()
        cursor = conn.cursor()
        try:
            cursor.execute(
                'INSERT INTO refresh_tokens (user_id, token_hash, expires_at) VALUES (?, ?, ?)',
                (user_id, token_hash, expires_at)
            )
            conn.commit()
            return cursor.lastrowid
        except sqlite3.IntegrityError:
            return None
        finally:
            conn.close()
    
    @staticmethod
    def get_by_hash(token_hash):
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM refresh_tokens WHERE token_hash = ?', (token_hash,))
        row = cursor.fetchone()
        conn.close()
        return dict(row) if row else None
    
    @staticmethod
    def delete_by_hash(token_hash):
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute('DELETE FROM refresh_tokens WHERE token_hash = ?', (token_hash,))
        conn.commit()
        conn.close()
    
    @staticmethod
    def delete_by_user(user_id):
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute('DELETE FROM refresh_tokens WHERE user_id = ?', (user_id,))
        conn.commit()
        conn.close()

class TokenBlacklistModel:
    @staticmethod
    def add(token_hash, expires_at):
        conn = get_db_connection()
        cursor = conn.cursor()
        try:
            cursor.execute(
                'INSERT INTO token_blacklist (token_hash, expires_at) VALUES (?, ?)',
                (token_hash, expires_at)
            )
            conn.commit()
            return cursor.lastrowid
        except sqlite3.IntegrityError:
            return None
        finally:
            conn.close()
    
    @staticmethod
    def is_blacklisted(token_hash):
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM token_blacklist WHERE token_hash = ?', (token_hash,))
        row = cursor.fetchone()
        conn.close()
        return row is not None

class SessionModel:
    @staticmethod
    def create(user_id, token_hash, ip_address=None, user_agent=None):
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
    def get_by_token_hash(token_hash):
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM sessions WHERE token_hash = ?', (token_hash,))
        row = cursor.fetchone()
        conn.close()
        return dict(row) if row else None
    
    @staticmethod
    def update_activity(token_hash):
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute(
            'UPDATE sessions SET last_activity = CURRENT_TIMESTAMP WHERE token_hash = ?',
            (token_hash,)
        )
        conn.commit()
        conn.close()
    
    @staticmethod
    def delete_by_user(user_id):
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute('DELETE FROM sessions WHERE user_id = ?', (user_id,))
        conn.commit()
        conn.close()
