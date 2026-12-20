import sqlite3
import secrets
import hashlib
import hmac
import json
import base64
from datetime import datetime, timedelta
from typing import Optional, Dict, Tuple
import os

SECRET_KEY = os.environ.get('JWT_SECRET', secrets.token_hex(32))
ACCESS_TOKEN_EXPIRY = 15
REFRESH_TOKEN_EXPIRY = 7 * 24 * 60

def init_db():
    conn = sqlite3.connect('auth.db')
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE NOT NULL,
        password_hash TEXT NOT NULL,
        created_at TEXT NOT NULL
    )''')
    c.execute('''CREATE TABLE IF NOT EXISTS refresh_tokens (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER NOT NULL,
        token_hash TEXT UNIQUE NOT NULL,
        expires_at TEXT NOT NULL,
        created_at TEXT NOT NULL,
        FOREIGN KEY (user_id) REFERENCES users(id)
    )''')
    c.execute('''CREATE TABLE IF NOT EXISTS blacklisted_tokens (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        token_hash TEXT UNIQUE NOT NULL,
        blacklisted_at TEXT NOT NULL
    )''')
    conn.commit()
    conn.close()

def hash_password(password: str) -> str:
    salt = secrets.token_hex(16)
    pwd_hash = hashlib.pbkdf2_hmac('sha256', password.encode(), salt.encode(), 100000)
    return f"{salt}${pwd_hash.hex()}"

def verify_password(password: str, stored_hash: str) -> bool:
    salt, pwd_hash = stored_hash.split('$')
    new_hash = hashlib.pbkdf2_hmac('sha256', password.encode(), salt.encode(), 100000)
    return new_hash.hex() == pwd_hash

def base64url_encode(data: bytes) -> str:
    return base64.urlsafe_b64encode(data).rstrip(b'=').decode('utf-8')

def base64url_decode(data: str) -> bytes:
    padding = 4 - (len(data) % 4)
    if padding != 4:
        data += '=' * padding
    return base64.urlsafe_b64decode(data)

def create_jwt(payload: Dict, expiry_minutes: int) -> str:
    header = {"alg": "HS256", "typ": "JWT"}
    exp_time = datetime.utcnow() + timedelta(minutes=expiry_minutes)
    payload['exp'] = int(exp_time.timestamp())
    payload['iat'] = int(datetime.utcnow().timestamp())
    
    header_encoded = base64url_encode(json.dumps(header).encode())
    payload_encoded = base64url_encode(json.dumps(payload).encode())
    
    message = f"{header_encoded}.{payload_encoded}"
    signature = hmac.new(SECRET_KEY.encode(), message.encode(), hashlib.sha256).digest()
    signature_encoded = base64url_encode(signature)
    
    return f"{message}.{signature_encoded}"

def verify_jwt(token: str) -> Optional[Dict]:
    try:
        parts = token.split('.')
        if len(parts) != 3:
            return None
        
        header_encoded, payload_encoded, signature_encoded = parts
        message = f"{header_encoded}.{payload_encoded}"
        
        expected_signature = hmac.new(SECRET_KEY.encode(), message.encode(), hashlib.sha256).digest()
        expected_signature_encoded = base64url_encode(expected_signature)
        
        if not hmac.compare_digest(signature_encoded, expected_signature_encoded):
            return None
        
        payload = json.loads(base64url_decode(payload_encoded))
        
        if payload.get('exp', 0) < datetime.utcnow().timestamp():
            return None
        
        return payload
    except Exception:
        return None

def hash_token(token: str) -> str:
    return hashlib.sha256(token.encode()).hexdigest()

def is_token_blacklisted(token: str) -> bool:
    conn = sqlite3.connect('auth.db')
    c = conn.cursor()
    token_hash = hash_token(token)
    c.execute('SELECT 1 FROM blacklisted_tokens WHERE token_hash = ?', (token_hash,))
    result = c.fetchone()
    conn.close()
    return result is not None

def blacklist_token(token: str):
    conn = sqlite3.connect('auth.db')
    c = conn.cursor()
    token_hash = hash_token(token)
    c.execute('INSERT OR IGNORE INTO blacklisted_tokens (token_hash, blacklisted_at) VALUES (?, ?)',
              (token_hash, datetime.utcnow().isoformat()))
    conn.commit()
    conn.close()

def register_user(username: str, password: str) -> Tuple[bool, str]:
    conn = sqlite3.connect('auth.db')
    c = conn.cursor()
    try:
        pwd_hash = hash_password(password)
        c.execute('INSERT INTO users (username, password_hash, created_at) VALUES (?, ?, ?)',
                  (username, pwd_hash, datetime.utcnow().isoformat()))
        conn.commit()
        conn.close()
        return True, "User registered successfully"
    except sqlite3.IntegrityError:
        conn.close()
        return False, "Username already exists"

def login_user(username: str, password: str) -> Optional[Dict]:
    conn = sqlite3.connect('auth.db')
    c = conn.cursor()
    c.execute('SELECT id, password_hash FROM users WHERE username = ?', (username,))
    result = c.fetchone()
    
    if not result:
        conn.close()
        return None
    
    user_id, pwd_hash = result
    if not verify_password(password, pwd_hash):
        conn.close()
        return None
    
    access_token = create_jwt({'user_id': user_id, 'username': username, 'type': 'access'}, ACCESS_TOKEN_EXPIRY)
    refresh_token_raw = secrets.token_urlsafe(32)
    refresh_token = create_jwt({'user_id': user_id, 'username': username, 'type': 'refresh', 'jti': refresh_token_raw}, REFRESH_TOKEN_EXPIRY)
    
    token_hash = hash_token(refresh_token_raw)
    expires_at = datetime.utcnow() + timedelta(minutes=REFRESH_TOKEN_EXPIRY)
    c.execute('INSERT INTO refresh_tokens (user_id, token_hash, expires_at, created_at) VALUES (?, ?, ?, ?)',
              (user_id, token_hash, expires_at.isoformat(), datetime.utcnow().isoformat()))
    conn.commit()
    conn.close()
    
    return {
        'access_token': access_token,
        'refresh_token': refresh_token,
        'token_type': 'Bearer',
        'expires_in': ACCESS_TOKEN_EXPIRY * 60
    }

def refresh_access_token(refresh_token: str) -> Optional[Dict]:
    payload = verify_jwt(refresh_token)
    if not payload or payload.get('type') != 'refresh':
        return None
    
    jti = payload.get('jti')
    if not jti:
        return None
    
    token_hash = hash_token(jti)
    conn = sqlite3.connect('auth.db')
    c = conn.cursor()
    c.execute('SELECT user_id, expires_at FROM refresh_tokens WHERE token_hash = ?', (token_hash,))
    result = c.fetchone()
    
    if not result:
        conn.close()
        return None
    
    user_id, expires_at = result
    if datetime.fromisoformat(expires_at) < datetime.utcnow():
        c.execute('DELETE FROM refresh_tokens WHERE token_hash = ?', (token_hash,))
        conn.commit()
        conn.close()
        return None
    
    c.execute('DELETE FROM refresh_tokens WHERE token_hash = ?', (token_hash,))
    
    c.execute('SELECT username FROM users WHERE id = ?', (user_id,))
    username = c.fetchone()[0]
    
    new_access_token = create_jwt({'user_id': user_id, 'username': username, 'type': 'access'}, ACCESS_TOKEN_EXPIRY)
    new_refresh_token_raw = secrets.token_urlsafe(32)
    new_refresh_token = create_jwt({'user_id': user_id, 'username': username, 'type': 'refresh', 'jti': new_refresh_token_raw}, REFRESH_TOKEN_EXPIRY)
    
    new_token_hash = hash_token(new_refresh_token_raw)
    new_expires_at = datetime.utcnow() + timedelta(minutes=REFRESH_TOKEN_EXPIRY)
    c.execute('INSERT INTO refresh_tokens (user_id, token_hash, expires_at, created_at) VALUES (?, ?, ?, ?)',
              (user_id, new_token_hash, new_expires_at.isoformat(), datetime.utcnow().isoformat()))
    conn.commit()
    conn.close()
    
    return {
        'access_token': new_access_token,
        'refresh_token': new_refresh_token,
        'token_type': 'Bearer',
        'expires_in': ACCESS_TOKEN_EXPIRY * 60
    }

def logout_user(refresh_token: str) -> bool:
    payload = verify_jwt(refresh_token)
    if not payload or payload.get('type') != 'refresh':
        return False
    
    jti = payload.get('jti')
    if not jti:
        return False
    
    token_hash = hash_token(jti)
    conn = sqlite3.connect('auth.db')
    c = conn.cursor()
    c.execute('DELETE FROM refresh_tokens WHERE token_hash = ?', (token_hash,))
    conn.commit()
    conn.close()
    return True

def validate_access_token(access_token: str) -> Optional[Dict]:
    if is_token_blacklisted(access_token):
        return None
    
    payload = verify_jwt(access_token)
    if not payload or payload.get('type') != 'access':
        return None
    
    return payload

def main():
    init_db()
    
    print("Multi-User Authentication System")
    print("=" * 40)
    
    success, msg = register_user("alice", "password123")
    print(f"Register alice: {msg}")
    
    success, msg = register_user("bob", "securepass456")
    print(f"Register bob: {msg}")
    
    print("\nLogin alice:")
    tokens = login_user("alice", "password123")
    if tokens:
        print(f"Access Token: {tokens['access_token'][:50]}...")
        print(f"Refresh Token: {tokens['refresh_token'][:50]}...")
        print(f"Expires in: {tokens['expires_in']} seconds")
        
        print("\nValidate access token:")
        payload = validate_access_token(tokens['access_token'])
        if payload:
            print(f"Valid token for user: {payload['username']}")
        
        print("\nRefresh tokens:")
        new_tokens = refresh_access_token(tokens['refresh_token'])
        if new_tokens:
            print(f"New Access Token: {new_tokens['access_token'][:50]}...")
            print(f"New Refresh Token: {new_tokens['refresh_token'][:50]}...")
            
            print("\nBlacklist old access token:")
            blacklist_token(tokens['access_token'])
            print("Token blacklisted")
            
            print("\nTry to validate blacklisted token:")
            payload = validate_access_token(tokens['access_token'])
            if payload:
                print("Token is valid")
            else:
                print("Token is invalid (blacklisted)")
            
            print("\nLogout:")
            if logout_user(new_tokens['refresh_token']):
                print("Logged out successfully")
            
            print("\nTry to refresh with logged out token:")
            result = refresh_access_token(new_tokens['refresh_token'])
            if result:
                print("Refresh successful")
            else:
                print("Refresh failed (token invalidated)")
    else:
        print("Login failed")
    
    print("\nLogin bob:")
    tokens = login_user("bob", "securepass456")
    if tokens:
        print(f"Access Token: {tokens['access_token'][:50]}...")
        payload = validate_access_token(tokens['access_token'])
        if payload:
            print(f"Valid token for user: {payload['username']}")

if __name__ == '__main__':
    main()
