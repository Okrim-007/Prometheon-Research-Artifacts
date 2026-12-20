import sqlite3
from datetime import datetime, timedelta
import bcrypt
from src.database import get_db, close_db

class User:
    @staticmethod
    def create(username, password):
        conn = get_db()
        cursor = conn.cursor()
        password_hash = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt(rounds=12)).decode('utf-8')
        try:
            cursor.execute('INSERT INTO users (username, password_hash) VALUES (?, ?)', (username, password_hash))
            conn.commit()
            user_id = cursor.lastrowid
            close_db(conn)
            return {'id': user_id, 'username': username}
        except sqlite3.IntegrityError:
            close_db(conn)
            return None
    
    @staticmethod
    def get_by_username(username):
        conn = get_db()
        cursor = conn.cursor()
        cursor.execute('SELECT id, username, password_hash FROM users WHERE username = ?', (username,))
        row = cursor.fetchone()
        close_db(conn)
        if row:
            return {'id': row[0], 'username': row[1], 'password_hash': row[2]}
        return None
    
    @staticmethod
    def verify_password(password, password_hash):
        return bcrypt.checkpw(password.encode('utf-8'), password_hash.encode('utf-8'))

class RefreshToken:
    @staticmethod
    def create(user_id, token_hash, expires_at):
        conn = get_db()
        cursor = conn.cursor()
        cursor.execute('INSERT INTO refresh_tokens (user_id, token_hash, expires_at) VALUES (?, ?, ?)',
                      (user_id, token_hash, expires_at))
        conn.commit()
        close_db(conn)
    
    @staticmethod
    def get_by_hash(token_hash):
        conn = get_db()
        cursor = conn.cursor()
        cursor.execute('SELECT id, user_id, token_hash, expires_at FROM refresh_tokens WHERE token_hash = ?', (token_hash,))
        row = cursor.fetchone()
        close_db(conn)
        if row:
            return {'id': row[0], 'user_id': row[1], 'token_hash': row[2], 'expires_at': row[3]}
        return None
    
    @staticmethod
    def delete(token_hash):
        conn = get_db()
        cursor = conn.cursor()
        cursor.execute('DELETE FROM refresh_tokens WHERE token_hash = ?', (token_hash,))
        conn.commit()
        close_db(conn)

class TokenBlacklist:
    @staticmethod
    def add(token_hash, expires_at):
        conn = get_db()
        cursor = conn.cursor()
        try:
            cursor.execute('INSERT INTO token_blacklist (token_hash, expires_at) VALUES (?, ?)',
                          (token_hash, expires_at))
            conn.commit()
        except sqlite3.IntegrityError:
            pass
        close_db(conn)
    
    @staticmethod
    def is_blacklisted(token_hash):
        conn = get_db()
        cursor = conn.cursor()
        cursor.execute('SELECT id FROM token_blacklist WHERE token_hash = ?', (token_hash,))
        result = cursor.fetchone()
        close_db(conn)
        return result is not None
    
    @staticmethod
    def cleanup_expired():
        conn = get_db()
        cursor = conn.cursor()
        now = datetime.utcnow().isoformat()
        cursor.execute('DELETE FROM token_blacklist WHERE expires_at < ?', (now,))
        conn.commit()
        close_db(conn)
