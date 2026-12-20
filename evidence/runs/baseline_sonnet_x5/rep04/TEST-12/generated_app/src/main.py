import sqlite3
import secrets
import hashlib
import hmac
import json
import base64
from datetime import datetime, timedelta
from typing import Optional, Dict, Tuple


class JWTAuth:
    def __init__(self, db_path: str = "auth.db", secret_key: Optional[str] = None):
        self.db_path = db_path
        self.secret_key = secret_key or secrets.token_hex(32)
        self.access_token_expiry = timedelta(minutes=15)
        self.refresh_token_expiry = timedelta(days=7)
        self._init_db()

    def _init_db(self):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT UNIQUE NOT NULL,
                password_hash TEXT NOT NULL,
                created_at TEXT NOT NULL
            )
        """)
        
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS refresh_tokens (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER NOT NULL,
                token_hash TEXT UNIQUE NOT NULL,
                expires_at TEXT NOT NULL,
                created_at TEXT NOT NULL,
                revoked INTEGER DEFAULT 0,
                FOREIGN KEY (user_id) REFERENCES users(id)
            )
        """)
        
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS token_blacklist (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                token_hash TEXT UNIQUE NOT NULL,
                blacklisted_at TEXT NOT NULL
            )
        """)
        
        conn.commit()
        conn.close()

    def _hash_password(self, password: str) -> str:
        salt = secrets.token_hex(16)
        pwd_hash = hashlib.pbkdf2_hmac('sha256', password.encode(), salt.encode(), 100000)
        return f"{salt}${pwd_hash.hex()}"

    def _verify_password(self, password: str, stored_hash: str) -> bool:
        salt, pwd_hash = stored_hash.split('$')
        computed_hash = hashlib.pbkdf2_hmac('sha256', password.encode(), salt.encode(), 100000)
        return computed_hash.hex() == pwd_hash

    def _create_jwt(self, payload: Dict, expiry: timedelta) -> str:
        header = {"alg": "HS256", "typ": "JWT"}
        payload["exp"] = (datetime.utcnow() + expiry).isoformat()
        payload["iat"] = datetime.utcnow().isoformat()
        
        header_b64 = base64.urlsafe_b64encode(json.dumps(header).encode()).decode().rstrip('=')
        payload_b64 = base64.urlsafe_b64encode(json.dumps(payload).encode()).decode().rstrip('=')
        
        message = f"{header_b64}.{payload_b64}"
        signature = hmac.new(self.secret_key.encode(), message.encode(), hashlib.sha256).digest()
        signature_b64 = base64.urlsafe_b64encode(signature).decode().rstrip('=')
        
        return f"{message}.{signature_b64}"

    def _verify_jwt(self, token: str) -> Optional[Dict]:
        try:
            parts = token.split('.')
            if len(parts) != 3:
                return None
            
            header_b64, payload_b64, signature_b64 = parts
            message = f"{header_b64}.{payload_b64}"
            
            expected_signature = hmac.new(self.secret_key.encode(), message.encode(), hashlib.sha256).digest()
            expected_signature_b64 = base64.urlsafe_b64encode(expected_signature).decode().rstrip('=')
            
            if not hmac.compare_digest(signature_b64, expected_signature_b64):
                return None
            
            padding = '=' * (4 - len(payload_b64) % 4) if len(payload_b64) % 4 else ''
            payload = json.loads(base64.urlsafe_b64decode(payload_b64 + padding))
            
            exp_time = datetime.fromisoformat(payload['exp'])
            if datetime.utcnow() > exp_time:
                return None
            
            return payload
        except Exception:
            return None

    def _hash_token(self, token: str) -> str:
        return hashlib.sha256(token.encode()).hexdigest()

    def register_user(self, username: str, password: str) -> bool:
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            password_hash = self._hash_password(password)
            created_at = datetime.utcnow().isoformat()
            
            cursor.execute(
                "INSERT INTO users (username, password_hash, created_at) VALUES (?, ?, ?)",
                (username, password_hash, created_at)
            )
            
            conn.commit()
            conn.close()
            return True
        except sqlite3.IntegrityError:
            return False

    def login(self, username: str, password: str) -> Optional[Tuple[str, str]]:
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute("SELECT id, password_hash FROM users WHERE username = ?", (username,))
        result = cursor.fetchone()
        
        if not result:
            conn.close()
            return None
        
        user_id, password_hash = result
        
        if not self._verify_password(password, password_hash):
            conn.close()
            return None
        
        access_token = self._create_jwt(
            {"user_id": user_id, "username": username, "type": "access"},
            self.access_token_expiry
        )
        
        refresh_token_raw = secrets.token_urlsafe(32)
        refresh_token = self._create_jwt(
            {"user_id": user_id, "token": refresh_token_raw, "type": "refresh"},
            self.refresh_token_expiry
        )
        
        token_hash = self._hash_token(refresh_token_raw)
        expires_at = (datetime.utcnow() + self.refresh_token_expiry).isoformat()
        created_at = datetime.utcnow().isoformat()
        
        cursor.execute(
            "INSERT INTO refresh_tokens (user_id, token_hash, expires_at, created_at) VALUES (?, ?, ?, ?)",
            (user_id, token_hash, expires_at, created_at)
        )
        
        conn.commit()
        conn.close()
        
        return access_token, refresh_token

    def verify_access_token(self, token: str) -> Optional[Dict]:
        token_hash = self._hash_token(token)
        
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute("SELECT 1 FROM token_blacklist WHERE token_hash = ?", (token_hash,))
        if cursor.fetchone():
            conn.close()
            return None
        conn.close()
        
        payload = self._verify_jwt(token)
        if payload and payload.get('type') == 'access':
            return payload
        return None

    def refresh_access_token(self, refresh_token: str) -> Optional[Tuple[str, str]]:
        payload = self._verify_jwt(refresh_token)
        if not payload or payload.get('type') != 'refresh':
            return None
        
        user_id = payload['user_id']
        token_raw = payload['token']
        token_hash = self._hash_token(token_raw)
        
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute(
            "SELECT id, revoked FROM refresh_tokens WHERE user_id = ? AND token_hash = ?",
            (user_id, token_hash)
        )
        result = cursor.fetchone()
        
        if not result or result[1] == 1:
            conn.close()
            return None
        
        token_id = result[0]
        
        cursor.execute("UPDATE refresh_tokens SET revoked = 1 WHERE id = ?", (token_id,))
        
        cursor.execute("SELECT username FROM users WHERE id = ?", (user_id,))
        username = cursor.fetchone()[0]
        
        new_access_token = self._create_jwt(
            {"user_id": user_id, "username": username, "type": "access"},
            self.access_token_expiry
        )
        
        new_refresh_token_raw = secrets.token_urlsafe(32)
        new_refresh_token = self._create_jwt(
            {"user_id": user_id, "token": new_refresh_token_raw, "type": "refresh"},
            self.refresh_token_expiry
        )
        
        new_token_hash = self._hash_token(new_refresh_token_raw)
        expires_at = (datetime.utcnow() + self.refresh_token_expiry).isoformat()
        created_at = datetime.utcnow().isoformat()
        
        cursor.execute(
            "INSERT INTO refresh_tokens (user_id, token_hash, expires_at, created_at) VALUES (?, ?, ?, ?)",
            (user_id, new_token_hash, expires_at, created_at)
        )
        
        conn.commit()
        conn.close()
        
        return new_access_token, new_refresh_token

    def blacklist_token(self, token: str) -> bool:
        token_hash = self._hash_token(token)
        
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            blacklisted_at = datetime.utcnow().isoformat()
            cursor.execute(
                "INSERT INTO token_blacklist (token_hash, blacklisted_at) VALUES (?, ?)",
                (token_hash, blacklisted_at)
            )
            
            conn.commit()
            conn.close()
            return True
        except sqlite3.IntegrityError:
            return False

    def logout(self, refresh_token: str) -> bool:
        payload = self._verify_jwt(refresh_token)
        if not payload or payload.get('type') != 'refresh':
            return False
        
        token_raw = payload['token']
        token_hash = self._hash_token(token_raw)
        
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute(
            "UPDATE refresh_tokens SET revoked = 1 WHERE token_hash = ?",
            (token_hash,)
        )
        
        conn.commit()
        conn.close()
        return True


if __name__ == "__main__":
    auth = JWTAuth()
    
    print("=== Multi-User Authentication System ===")
    print()
    
    print("Registering users...")
    auth.register_user("alice", "password123")
    auth.register_user("bob", "securepass456")
    print("Users registered: alice, bob")
    print()
    
    print("Logging in as alice...")
    access_token, refresh_token = auth.login("alice", "password123")
    print(f"Access Token: {access_token[:50]}...")
    print(f"Refresh Token: {refresh_token[:50]}...")
    print()
    
    print("Verifying access token...")
    payload = auth.verify_access_token(access_token)
    if payload:
        print(f"Token valid! User: {payload['username']}, ID: {payload['user_id']}")
    print()
    
    print("Refreshing access token...")
    new_access_token, new_refresh_token = auth.refresh_access_token(refresh_token)
    print(f"New Access Token: {new_access_token[:50]}...")
    print(f"New Refresh Token: {new_refresh_token[:50]}...")
    print("Old refresh token has been revoked (rotation)")
    print()
    
    print("Blacklisting access token...")
    auth.blacklist_token(new_access_token)
    print("Token blacklisted")
    print()
    
    print("Verifying blacklisted token...")
    payload = auth.verify_access_token(new_access_token)
    if payload is None:
        print("Token rejected (blacklisted)")
    print()
    
    print("Logging out (revoking refresh token)...")
    auth.logout(new_refresh_token)
    print("Logged out successfully")
    print()
    
    print("Attempting to use revoked refresh token...")
    result = auth.refresh_access_token(new_refresh_token)
    if result is None:
        print("Refresh token rejected (revoked)")
