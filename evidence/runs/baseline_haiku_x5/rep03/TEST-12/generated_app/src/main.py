import json
import sqlite3
import hashlib
import secrets
import hmac
from datetime import datetime, timedelta
from base64 import urlsafe_b64encode, urlsafe_b64decode
from typing import Optional, Dict, Tuple
import os

DB_PATH = "auth.db"
SECRET_KEY = os.environ.get("SECRET_KEY", "dev-secret-key-change-in-production")
ACCESS_TOKEN_EXPIRY = 15  # minutes
REFRESH_TOKEN_EXPIRY = 7  # days

def init_db():
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    c.execute("""
        CREATE TABLE IF NOT EXISTS refresh_tokens (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            token_hash TEXT UNIQUE NOT NULL,
            rotation_count INTEGER DEFAULT 0,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            expires_at TIMESTAMP NOT NULL,
            FOREIGN KEY (user_id) REFERENCES users(id)
        )
    """)
    c.execute("""
        CREATE TABLE IF NOT EXISTS token_blacklist (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            token_hash TEXT UNIQUE NOT NULL,
            blacklisted_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            expires_at TIMESTAMP NOT NULL
        )
    """)
    conn.commit()
    conn.close()

def hash_password(password: str) -> str:
    return hashlib.sha256(password.encode()).hexdigest()

def hash_token(token: str) -> str:
    return hashlib.sha256(token.encode()).hexdigest()

def create_jwt(payload: Dict, secret: str, expiry_minutes: int) -> str:
    header = {"alg": "HS256", "typ": "JWT"}
    now = datetime.utcnow()
    payload["iat"] = int(now.timestamp())
    payload["exp"] = int((now + timedelta(minutes=expiry_minutes)).timestamp())
    
    header_encoded = urlsafe_b64encode(json.dumps(header).encode()).decode().rstrip("=")
    payload_encoded = urlsafe_b64encode(json.dumps(payload).encode()).decode().rstrip("=")
    
    message = f"{header_encoded}.{payload_encoded}"
    signature = hmac.new(secret.encode(), message.encode(), hashlib.sha256).digest()
    signature_encoded = urlsafe_b64encode(signature).decode().rstrip("=")
    
    return f"{message}.{signature_encoded}"

def verify_jwt(token: str, secret: str) -> Optional[Dict]:
    try:
        parts = token.split(".")
        if len(parts) != 3:
            return None
        
        header_encoded, payload_encoded, signature_encoded = parts
        
        # Add padding
        padding = 4 - len(payload_encoded) % 4
        if padding != 4:
            payload_encoded += "=" * padding
        
        payload_data = json.loads(urlsafe_b64decode(payload_encoded))
        
        # Verify signature
        message = f"{header_encoded}.{payload_encoded.rstrip('=')}"
        expected_signature = hmac.new(secret.encode(), message.encode(), hashlib.sha256).digest()
        expected_sig_encoded = urlsafe_b64encode(expected_signature).decode().rstrip("=")
        
        if not hmac.compare_digest(signature_encoded, expected_sig_encoded):
            return None
        
        # Check expiry
        if payload_data.get("exp", 0) < datetime.utcnow().timestamp():
            return None
        
        return payload_data
    except Exception:
        return None

def register_user(username: str, password: str) -> Tuple[bool, str]:
    try:
        conn = sqlite3.connect(DB_PATH)
        c = conn.cursor()
        password_hash = hash_password(password)
        c.execute("INSERT INTO users (username, password_hash) VALUES (?, ?)", (username, password_hash))
        conn.commit()
        conn.close()
        return True, "User registered successfully"
    except sqlite3.IntegrityError:
        return False, "Username already exists"
    except Exception as e:
        return False, str(e)

def login_user(username: str, password: str) -> Tuple[bool, Optional[Dict]]:
    try:
        conn = sqlite3.connect(DB_PATH)
        c = conn.cursor()
        password_hash = hash_password(password)
        c.execute("SELECT id FROM users WHERE username = ? AND password_hash = ?", (username, password_hash))
        user = c.fetchone()
        conn.close()
        
        if not user:
            return False, None
        
        user_id = user[0]
        access_token = create_jwt({"sub": username, "user_id": user_id, "type": "access"}, SECRET_KEY, ACCESS_TOKEN_EXPIRY)
        refresh_token = secrets.token_urlsafe(32)
        refresh_token_hash = hash_token(refresh_token)
        
        conn = sqlite3.connect(DB_PATH)
        c = conn.cursor()
        expires_at = datetime.utcnow() + timedelta(days=REFRESH_TOKEN_EXPIRY)
        c.execute(
            "INSERT INTO refresh_tokens (user_id, token_hash, expires_at) VALUES (?, ?, ?)",
            (user_id, refresh_token_hash, expires_at)
        )
        conn.commit()
        conn.close()
        
        return True, {
            "access_token": access_token,
            "refresh_token": refresh_token,
            "token_type": "Bearer",
            "expires_in": ACCESS_TOKEN_EXPIRY * 60
        }
    except Exception as e:
        return False, None

def refresh_access_token(refresh_token: str) -> Tuple[bool, Optional[Dict]]:
    try:
        refresh_token_hash = hash_token(refresh_token)
        conn = sqlite3.connect(DB_PATH)
        c = conn.cursor()
        
        c.execute(
            "SELECT user_id, expires_at FROM refresh_tokens WHERE token_hash = ? AND expires_at > datetime('now')",
            (refresh_token_hash,)
        )
        result = c.fetchone()
        
        if not result:
            conn.close()
            return False, None
        
        user_id = result[0]
        c.execute("SELECT username FROM users WHERE id = ?", (user_id,))
        user = c.fetchone()
        
        if not user:
            conn.close()
            return False, None
        
        username = user[0]
        
        # Rotate refresh token
        c.execute("DELETE FROM refresh_tokens WHERE token_hash = ?", (refresh_token_hash,))
        
        new_refresh_token = secrets.token_urlsafe(32)
        new_refresh_token_hash = hash_token(new_refresh_token)
        expires_at = datetime.utcnow() + timedelta(days=REFRESH_TOKEN_EXPIRY)
        c.execute(
            "INSERT INTO refresh_tokens (user_id, token_hash, expires_at) VALUES (?, ?, ?)",
            (user_id, new_refresh_token_hash, expires_at)
        )
        conn.commit()
        conn.close()
        
        new_access_token = create_jwt({"sub": username, "user_id": user_id, "type": "access"}, SECRET_KEY, ACCESS_TOKEN_EXPIRY)
        
        return True, {
            "access_token": new_access_token,
            "refresh_token": new_refresh_token,
            "token_type": "Bearer",
            "expires_in": ACCESS_TOKEN_EXPIRY * 60
        }
    except Exception as e:
        return False, None

def blacklist_token(token: str) -> bool:
    try:
        payload = verify_jwt(token, SECRET_KEY)
        if not payload:
            return False
        
        token_hash = hash_token(token)
        expires_at = datetime.utcfromtimestamp(payload.get("exp", 0))
        
        conn = sqlite3.connect(DB_PATH)
        c = conn.cursor()
        c.execute(
            "INSERT INTO token_blacklist (token_hash, expires_at) VALUES (?, ?)",
            (token_hash, expires_at)
        )
        conn.commit()
        conn.close()
        return True
    except Exception:
        return False

def is_token_blacklisted(token: str) -> bool:
    try:
        token_hash = hash_token(token)
        conn = sqlite3.connect(DB_PATH)
        c = conn.cursor()
        c.execute(
            "SELECT id FROM token_blacklist WHERE token_hash = ? AND expires_at > datetime('now')",
            (token_hash,)
        )
        result = c.fetchone()
        conn.close()
        return result is not None
    except Exception:
        return False

def verify_access_token(token: str) -> Tuple[bool, Optional[Dict]]:
    if is_token_blacklisted(token):
        return False, None
    
    payload = verify_jwt(token, SECRET_KEY)
    if payload and payload.get("type") == "access":
        return True, payload
    return False, None

def logout_user(access_token: str) -> bool:
    return blacklist_token(access_token)

if __name__ == "__main__":
    init_db()
    
    # Demo
    print("=== Authentication System Demo ===")
    
    # Register
    success, msg = register_user("alice", "password123")
    print(f"Register alice: {msg}")
    
    success, msg = register_user("bob", "securepass")
    print(f"Register bob: {msg}")
    
    # Login
    success, tokens = login_user("alice", "password123")
    if success:
        print(f"\nLogin alice successful")
        access_token = tokens["access_token"]
        refresh_token = tokens["refresh_token"]
        print(f"Access token: {access_token[:50]}...")
        print(f"Refresh token: {refresh_token[:50]}...")
        
        # Verify access token
        valid, payload = verify_access_token(access_token)
        print(f"\nAccess token valid: {valid}")
        print(f"Payload: {payload}")
        
        # Refresh token
        success, new_tokens = refresh_access_token(refresh_token)
        if success:
            print(f"\nToken refreshed successfully")
            new_access_token = new_tokens["access_token"]
            print(f"New access token: {new_access_token[:50]}...")
            
            # Verify new token
            valid, payload = verify_access_token(new_access_token)
            print(f"New access token valid: {valid}")
        
        # Logout (blacklist token)
        logout_success = logout_user(new_access_token)
        print(f"\nLogout successful: {logout_success}")
        
        # Try to use blacklisted token
        valid, payload = verify_access_token(new_access_token)
        print(f"Blacklisted token valid: {valid}")
    else:
        print("Login failed")
