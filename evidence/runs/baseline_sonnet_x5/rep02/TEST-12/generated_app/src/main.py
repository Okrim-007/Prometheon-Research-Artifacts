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
    pwdhash = hashlib.pbkdf2_hmac('sha256', password.encode('utf-8'), salt.encode('utf-8'), 100000)
    return salt + ':' + pwdhash.hex()

def verify_password(stored_password: str, provided_password: str) -> bool:
    salt, pwdhash = stored_password.split(':')
    pwdhash_check = hashlib.pbkdf2_hmac('sha256', provided_password.encode('utf-8'), salt.encode('utf-8'), 100000)
    return pwdhash == pwdhash_check.hex()

def base64url_encode(data: bytes) -> str:
    return base64.urlsafe_b64encode(data).rstrip(b'=').decode('utf-8')

def base64url_decode(data: str) -> bytes:
    padding = 4 - (len(data) % 4)
    if padding != 4:
        data += '=' * padding
    return base64.urlsafe_b64decode(data)

def create_jwt(payload: Dict, expiry_minutes: int) -> str:
    header = {'alg': 'HS256', 'typ': 'JWT'}
    exp_time = datetime.utcnow() + timedelta(minutes=expiry_minutes)
    payload['exp'] = int(exp_time.timestamp())
    payload['iat'] = int(datetime.utcnow().timestamp())
    
    header_encoded = base64url_encode(json.dumps(header).encode('utf-8'))
    payload_encoded = base64url_encode(json.dumps(payload).encode('utf-8'))
    
    message = f"{header_encoded}.{payload_encoded}"
    signature = hmac.new(SECRET_KEY.encode('utf-8'), message.encode('utf-8'), hashlib.sha256).digest()
    signature_encoded = base64url_encode(signature)
    
    return f"{message}.{signature_encoded}"

def verify_jwt(token: str) -> Optional[Dict]:
    try:
        parts = token.split('.')
        if len(parts) != 3:
            return None
        
        header_encoded, payload_encoded, signature_encoded = parts
        message = f"{header_encoded}.{payload_encoded}"
        
        expected_signature = hmac.new(SECRET_KEY.encode('utf-8'), message.encode('utf-8'), hashlib.sha256).digest()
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
    return hashlib.sha256(token.encode('utf-8')).hexdigest()

def register_user(username: str, password: str) -> Tuple[bool, str]:
    conn = sqlite3.connect('auth.db')
    c = conn.cursor()
    try:
        password_hash = hash_password(password)
        created_at = datetime.utcnow().isoformat()
        c.execute('INSERT INTO users (username, password_hash, created_at) VALUES (?, ?, ?)',
                  (username, password_hash, created_at))
        conn.commit()
        return True, 'User registered successfully'
    except sqlite3.IntegrityError:
        return False, 'Username already exists'
    finally:
        conn.close()

def login_user(username: str, password: str) -> Tuple[bool, Optional[Dict]]:
    conn = sqlite3.connect('auth.db')
    c = conn.cursor()
    c.execute('SELECT id, password_hash FROM users WHERE username = ?', (username,))
    result = c.fetchone()
    
    if not result:
        conn.close()
        return False, None
    
    user_id, password_hash = result
    
    if not verify_password(password_hash, password):
        conn.close()
        return False, None
    
    access_token = create_jwt({'user_id': user_id, 'username': username}, ACCESS_TOKEN_EXPIRY)
    refresh_token = secrets.token_urlsafe(32)
    refresh_token_hash = hash_token(refresh_token)
    
    expires_at = (datetime.utcnow() + timedelta(minutes=REFRESH_TOKEN_EXPIRY)).isoformat()
    created_at = datetime.utcnow().isoformat()
    
    c.execute('INSERT INTO refresh_tokens (user_id, token_hash, expires_at, created_at) VALUES (?, ?, ?, ?)',
              (user_id, refresh_token_hash, expires_at, created_at))
    conn.commit()
    conn.close()
    
    return True, {
        'access_token': access_token,
        'refresh_token': refresh_token,
        'token_type': 'Bearer',
        'expires_in': ACCESS_TOKEN_EXPIRY * 60
    }

def refresh_access_token(refresh_token: str) -> Tuple[bool, Optional[Dict]]:
    conn = sqlite3.connect('auth.db')
    c = conn.cursor()
    
    refresh_token_hash = hash_token(refresh_token)
    
    c.execute('''SELECT rt.user_id, rt.expires_at, u.username 
                 FROM refresh_tokens rt 
                 JOIN users u ON rt.user_id = u.id 
                 WHERE rt.token_hash = ?''', (refresh_token_hash,))
    result = c.fetchone()
    
    if not result:
        conn.close()
        return False, None
    
    user_id, expires_at, username = result
    
    if datetime.fromisoformat(expires_at) < datetime.utcnow():
        c.execute('DELETE FROM refresh_tokens WHERE token_hash = ?', (refresh_token_hash,))
        conn.commit()
        conn.close()
        return False, None
    
    c.execute('DELETE FROM refresh_tokens WHERE token_hash = ?', (refresh_token_hash,))
    
    new_access_token = create_jwt({'user_id': user_id, 'username': username}, ACCESS_TOKEN_EXPIRY)
    new_refresh_token = secrets.token_urlsafe(32)
    new_refresh_token_hash = hash_token(new_refresh_token)
    
    new_expires_at = (datetime.utcnow() + timedelta(minutes=REFRESH_TOKEN_EXPIRY)).isoformat()
    created_at = datetime.utcnow().isoformat()
    
    c.execute('INSERT INTO refresh_tokens (user_id, token_hash, expires_at, created_at) VALUES (?, ?, ?, ?)',
              (user_id, new_refresh_token_hash, new_expires_at, created_at))
    conn.commit()
    conn.close()
    
    return True, {
        'access_token': new_access_token,
        'refresh_token': new_refresh_token,
        'token_type': 'Bearer',
        'expires_in': ACCESS_TOKEN_EXPIRY * 60
    }

def blacklist_token(token: str) -> bool:
    conn = sqlite3.connect('auth.db')
    c = conn.cursor()
    token_hash = hash_token(token)
    blacklisted_at = datetime.utcnow().isoformat()
    try:
        c.execute('INSERT INTO blacklisted_tokens (token_hash, blacklisted_at) VALUES (?, ?)',
                  (token_hash, blacklisted_at))
        conn.commit()
        return True
    except sqlite3.IntegrityError:
        return False
    finally:
        conn.close()

def is_token_blacklisted(token: str) -> bool:
    conn = sqlite3.connect('auth.db')
    c = conn.cursor()
    token_hash = hash_token(token)
    c.execute('SELECT 1 FROM blacklisted_tokens WHERE token_hash = ?', (token_hash,))
    result = c.fetchone()
    conn.close()
    return result is not None

def verify_access_token(token: str) -> Optional[Dict]:
    if is_token_blacklisted(token):
        return None
    return verify_jwt(token)

def logout_user(access_token: str, refresh_token: str) -> bool:
    blacklist_token(access_token)
    
    conn = sqlite3.connect('auth.db')
    c = conn.cursor()
    refresh_token_hash = hash_token(refresh_token)
    c.execute('DELETE FROM refresh_tokens WHERE token_hash = ?', (refresh_token_hash,))
    conn.commit()
    conn.close()
    return True

def cleanup_expired_tokens():
    conn = sqlite3.connect('auth.db')
    c = conn.cursor()
    now = datetime.utcnow().isoformat()
    c.execute('DELETE FROM refresh_tokens WHERE expires_at < ?', (now,))
    conn.commit()
    conn.close()

if __name__ == '__main__':
    init_db()
    
    print('=== Multi-User Authentication System ===')
    print('\n1. Register User')
    success, msg = register_user('alice', 'password123')
    print(f'Register alice: {msg}')
    
    success, msg = register_user('bob', 'securepass456')
    print(f'Register bob: {msg}')
    
    print('\n2. Login User')
    success, tokens = login_user('alice', 'password123')
    if success:
        print(f'Login successful!')
        print(f'Access Token: {tokens["access_token"][:50]}...')
        print(f'Refresh Token: {tokens["refresh_token"][:30]}...')
        alice_access = tokens['access_token']
        alice_refresh = tokens['refresh_token']
    
    print('\n3. Verify Access Token')
    payload = verify_access_token(alice_access)
    if payload:
        print(f'Token valid! User: {payload["username"]}, ID: {payload["user_id"]}')
    
    print('\n4. Refresh Access Token')
    success, new_tokens = refresh_access_token(alice_refresh)
    if success:
        print('Token refreshed successfully!')
        print(f'New Access Token: {new_tokens["access_token"][:50]}...')
        print(f'New Refresh Token: {new_tokens["refresh_token"][:30]}...')
        alice_access_new = new_tokens['access_token']
        alice_refresh_new = new_tokens['refresh_token']
    
    print('\n5. Old Refresh Token Invalid')
    success, _ = refresh_access_token(alice_refresh)
    print(f'Old refresh token works: {success}')
    
    print('\n6. Blacklist Token')
    blacklist_token(alice_access_new)
    payload = verify_access_token(alice_access_new)
    print(f'Blacklisted token valid: {payload is not None}')
    
    print('\n7. Logout User')
    success, tokens = login_user('bob', 'securepass456')
    if success:
        logout_user(tokens['access_token'], tokens['refresh_token'])
        print('User logged out successfully')
        payload = verify_access_token(tokens['access_token'])
        print(f'Token valid after logout: {payload is not None}')
    
    print('\n8. Cleanup Expired Tokens')
    cleanup_expired_tokens()
    print('Cleanup completed')
    
    print('\n=== Demo Complete ===')
