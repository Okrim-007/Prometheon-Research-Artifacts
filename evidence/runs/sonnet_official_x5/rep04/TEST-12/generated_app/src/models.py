import sqlite3
from datetime import datetime
from src.database import get_connection

class UserModel:
    @staticmethod
    def create(username, password_hash):
        conn = get_connection()
        cursor = conn.cursor()
        created_at = datetime.utcnow().isoformat()
        try:
            cursor.execute(
                'INSERT INTO users (username, password_hash, created_at) VALUES (?, ?, ?)',
                (username, password_hash, created_at)
            )
            conn.commit()
            user_id = cursor.lastrowid
            conn.close()
            return user_id
        except sqlite3.IntegrityError:
            conn.close()
            return None
    
    @staticmethod
    def get_by_username(username):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            'SELECT id, username, password_hash, created_at FROM users WHERE username = ?',
            (username,)
        )
        row = cursor.fetchone()
        conn.close()
        if row:
            return {
                'id': row[0],
                'username': row[1],
                'password_hash': row[2],
                'created_at': row[3]
            }
        return None
    
    @staticmethod
    def get_by_id(user_id):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            'SELECT id, username, password_hash, created_at FROM users WHERE id = ?',
            (user_id,)
        )
        row = cursor.fetchone()
        conn.close()
        if row:
            return {
                'id': row[0],
                'username': row[1],
                'password_hash': row[2],
                'created_at': row[3]
            }
        return None

class RefreshTokenModel:
    @staticmethod
    def create(user_id, token_hash, expires_at):
        conn = get_connection()
        cursor = conn.cursor()
        created_at = datetime.utcnow().isoformat()
        cursor.execute(
            'INSERT INTO refresh_tokens (user_id, token_hash, expires_at, created_at) VALUES (?, ?, ?, ?)',
            (user_id, token_hash, expires_at, created_at)
        )
        conn.commit()
        token_id = cursor.lastrowid
        conn.close()
        return token_id
    
    @staticmethod
    def get_by_token_hash(token_hash):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            'SELECT id, user_id, token_hash, expires_at, created_at FROM refresh_tokens WHERE token_hash = ?',
            (token_hash,)
        )
        row = cursor.fetchone()
        conn.close()
        if row:
            return {
                'id': row[0],
                'user_id': row[1],
                'token_hash': row[2],
                'expires_at': row[3],
                'created_at': row[4]
            }
        return None
    
    @staticmethod
    def delete_by_token_hash(token_hash):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute('DELETE FROM refresh_tokens WHERE token_hash = ?', (token_hash,))
        conn.commit()
        conn.close()
    
    @staticmethod
    def delete_by_user_id(user_id):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute('DELETE FROM refresh_tokens WHERE user_id = ?', (user_id,))
        conn.commit()
        conn.close()

class BlacklistedTokenModel:
    @staticmethod
    def create(jti, expires_at):
        conn = get_connection()
        cursor = conn.cursor()
        blacklisted_at = datetime.utcnow().isoformat()
        try:
            cursor.execute(
                'INSERT INTO blacklisted_tokens (jti, expires_at, blacklisted_at) VALUES (?, ?, ?)',
                (jti, expires_at, blacklisted_at)
            )
            conn.commit()
            conn.close()
            return True
        except sqlite3.IntegrityError:
            conn.close()
            return False
    
    @staticmethod
    def is_blacklisted(jti):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT id FROM blacklisted_tokens WHERE jti = ?', (jti,))
        row = cursor.fetchone()
        conn.close()
        return row is not None
    
    @staticmethod
    def delete_expired():
        conn = get_connection()
        cursor = conn.cursor()
        now = datetime.utcnow().isoformat()
        cursor.execute('DELETE FROM blacklisted_tokens WHERE expires_at < ?', (now,))
        deleted_count = cursor.rowcount
        conn.commit()
        conn.close()
        return deleted_count
