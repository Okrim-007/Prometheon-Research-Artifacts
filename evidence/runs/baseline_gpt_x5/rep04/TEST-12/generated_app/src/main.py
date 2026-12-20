import sqlite3
import hashlib
import hmac
import os
import time
import base64
import json
from http.server import HTTPServer, BaseHTTPRequestHandler
from urllib.parse import parse_qs

# Constants
JWT_SECRET = b'supersecretkeyforjwt'
JWT_ALGORITHM = 'HS256'
ACCESS_TOKEN_EXP = 300  # 5 minutes
REFRESH_TOKEN_EXP = 3600 * 24 * 7  # 7 days

DB_PATH = 'auth.db'

# Database setup and helpers
conn = sqlite3.connect(DB_PATH, check_same_thread=False)
c = conn.cursor()
c.execute('''
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT UNIQUE NOT NULL,
    password_hash TEXT NOT NULL,
    salt TEXT NOT NULL
)''')
c.execute('''
CREATE TABLE IF NOT EXISTS refresh_tokens (
    token TEXT PRIMARY KEY,
    user_id INTEGER NOT NULL,
    expires_at INTEGER NOT NULL,
    revoked INTEGER NOT NULL DEFAULT 0,
    FOREIGN KEY(user_id) REFERENCES users(id)
)''')
c.execute('''
CREATE TABLE IF NOT EXISTS blacklisted_tokens (
    token TEXT PRIMARY KEY
)''')
conn.commit()

# Password hashing

def hash_password(password: str, salt: bytes) -> str:
    return hashlib.pbkdf2_hmac('sha256', password.encode(), salt, 100_000).hex()

def verify_password(stored_hash: str, password: str, salt: bytes) -> bool:
    return hmac.compare_digest(stored_hash, hash_password(password, salt))

# JWT implementation

def base64url_encode(data: bytes) -> str:
    return base64.urlsafe_b64encode(data).rstrip(b'=').decode('utf-8')

def base64url_decode(data: str) -> bytes:
    padding = '=' * (-len(data) % 4)
    return base64.urlsafe_b64decode(data + padding)

def jwt_encode(payload: dict, secret: bytes) -> str:
    header = {'alg': JWT_ALGORITHM, 'typ': 'JWT'}
    header_b64 = base64url_encode(json.dumps(header, separators=(',', ':')).encode())
    payload_b64 = base64url_encode(json.dumps(payload, separators=(',', ':')).encode())
    signing_input = f'{header_b64}.{payload_b64}'.encode()
    signature = hmac.new(secret, signing_input, hashlib.sha256).digest()
    signature_b64 = base64url_encode(signature)
    return f'{header_b64}.{payload_b64}.{signature_b64}'

def jwt_decode(token: str, secret: bytes) -> dict | None:
    try:
        header_b64, payload_b64, signature_b64 = token.split('.')
        signing_input = f'{header_b64}.{payload_b64}'.encode()
        signature = base64url_decode(signature_b64)
        expected_sig = hmac.new(secret, signing_input, hashlib.sha256).digest()
        if not hmac.compare_digest(signature, expected_sig):
            return None
        payload_json = base64url_decode(payload_b64)
        payload = json.loads(payload_json)
        return payload
    except Exception:
        return None

# Token utilities

def create_access_token(user_id: int) -> str:
    now = int(time.time())
    payload = {
        'sub': user_id,
        'iat': now,
        'exp': now + ACCESS_TOKEN_EXP,
        'type': 'access'
    }
    return jwt_encode(payload, JWT_SECRET)

def create_refresh_token(user_id: int) -> str:
    now = int(time.time())
    token_bytes = os.urandom(32)
    token = base64url_encode(token_bytes)
    expires_at = now + REFRESH_TOKEN_EXP
    c.execute('INSERT INTO refresh_tokens (token, user_id, expires_at, revoked) VALUES (?, ?, ?, 0)',
              (token, user_id, expires_at))
    conn.commit()
    return token

def revoke_refresh_token(token: str) -> None:
    c.execute('UPDATE refresh_tokens SET revoked = 1 WHERE token = ?', (token,))
    conn.commit()

def is_refresh_token_valid(token: str) -> bool:
    now = int(time.time())
    c.execute('SELECT revoked, expires_at FROM refresh_tokens WHERE token = ?', (token,))
    row = c.fetchone()
    if not row:
        return False
    revoked, expires_at = row
    if revoked or expires_at < now:
        return False
    return True

# Blacklist access tokens

def blacklist_token(token: str) -> None:
    c.execute('INSERT OR IGNORE INTO blacklisted_tokens (token) VALUES (?)', (token,))
    conn.commit()

def is_token_blacklisted(token: str) -> bool:
    c.execute('SELECT 1 FROM blacklisted_tokens WHERE token = ?', (token,))
    return c.fetchone() is not None

# User management

def create_user(username: str, password: str) -> bool:
    salt = os.urandom(16)
    password_hash = hash_password(password, salt)
    try:
        c.execute('INSERT INTO users (username, password_hash, salt) VALUES (?, ?, ?)',
                  (username, password_hash, salt.hex()))
        conn.commit()
        return True
    except sqlite3.IntegrityError:
        return False

def authenticate_user(username: str, password: str) -> int | None:
    c.execute('SELECT id, password_hash, salt FROM users WHERE username = ?', (username,))
    row = c.fetchone()
    if not row:
        return None
    user_id, password_hash, salt_hex = row
    salt = bytes.fromhex(salt_hex)
    if verify_password(password_hash, password, salt):
        return user_id
    return None

# HTTP Server

class AuthHandler(BaseHTTPRequestHandler):
    def _set_headers(self, status=200, content_type='application/json'):
        self.send_response(status)
        self.send_header('Content-Type', content_type)
        self.end_headers()

    def _parse_json_body(self):
        length = int(self.headers.get('Content-Length', 0))
        if length == 0:
            return None
        body = self.rfile.read(length)
        try:
            return json.loads(body)
        except Exception:
            return None

    def do_POST(self):
        if self.path == '/register':
            data = self._parse_json_body()
            if not data or 'username' not in data or 'password' not in data:
                self._set_headers(400)
                self.wfile.write(json.dumps({'error': 'Missing username or password'}).encode())
                return
            success = create_user(data['username'], data['password'])
            if success:
                self._set_headers(201)
                self.wfile.write(json.dumps({'message': 'User created'}).encode())
            else:
                self._set_headers(409)
                self.wfile.write(json.dumps({'error': 'Username already exists'}).encode())

        elif self.path == '/login':
            data = self._parse_json_body()
            if not data or 'username' not in data or 'password' not in data:
                self._set_headers(400)
                self.wfile.write(json.dumps({'error': 'Missing username or password'}).encode())
                return
            user_id = authenticate_user(data['username'], data['password'])
            if user_id is None:
                self._set_headers(401)
                self.wfile.write(json.dumps({'error': 'Invalid credentials'}).encode())
                return
            access_token = create_access_token(user_id)
            refresh_token = create_refresh_token(user_id)
            self._set_headers(200)
            self.wfile.write(json.dumps({'access_token': access_token, 'refresh_token': refresh_token}).encode())

        elif self.path == '/refresh':
            data = self._parse_json_body()
            if not data or 'refresh_token' not in data:
                self._set_headers(400)
                self.wfile.write(json.dumps({'error': 'Missing refresh_token'}).encode())
                return
            refresh_token = data['refresh_token']
            if not is_refresh_token_valid(refresh_token):
                self._set_headers(401)
                self.wfile.write(json.dumps({'error': 'Invalid or revoked refresh token'}).encode())
                return
            # Rotate refresh token
            c.execute('SELECT user_id FROM refresh_tokens WHERE token = ?', (refresh_token,))
            row = c.fetchone()
            if not row:
                self._set_headers(401)
                self.wfile.write(json.dumps({'error': 'Invalid refresh token'}).encode())
                return
            user_id = row[0]
            revoke_refresh_token(refresh_token)
            new_refresh_token = create_refresh_token(user_id)
            new_access_token = create_access_token(user_id)
            self._set_headers(200)
            self.wfile.write(json.dumps({'access_token': new_access_token, 'refresh_token': new_refresh_token}).encode())

        elif self.path == '/logout':
            data = self._parse_json_body()
            if not data or 'refresh_token' not in data or 'access_token' not in data:
                self._set_headers(400)
                self.wfile.write(json.dumps({'error': 'Missing tokens'}).encode())
                return
            refresh_token = data['refresh_token']
            access_token = data['access_token']
            revoke_refresh_token(refresh_token)
            blacklist_token(access_token)
            self._set_headers(200)
            self.wfile.write(json.dumps({'message': 'Logged out'}).encode())

        else:
            self._set_headers(404)
            self.wfile.write(json.dumps({'error': 'Not found'}).encode())

    def do_GET(self):
        if self.path == '/protected':
            auth_header = self.headers.get('Authorization')
            if not auth_header or not auth_header.startswith('Bearer '):
                self._set_headers(401)
                self.wfile.write(json.dumps({'error': 'Missing or invalid Authorization header'}).encode())
                return
            token = auth_header.split(' ', 1)[1]
            if is_token_blacklisted(token):
                self._set_headers(401)
                self.wfile.write(json.dumps({'error': 'Token is blacklisted'}).encode())
                return
            payload = jwt_decode(token, JWT_SECRET)
            if not payload or payload.get('type') != 'access':
                self._set_headers(401)
                self.wfile.write(json.dumps({'error': 'Invalid token'}).encode())
                return
            now = int(time.time())
            if payload.get('exp', 0) < now:
                self._set_headers(401)
                self.wfile.write(json.dumps({'error': 'Token expired'}).encode())
                return
            user_id = payload.get('sub')
            self._set_headers(200)
            self.wfile.write(json.dumps({'message': f'Hello user {user_id}, you accessed a protected resource.'}).encode())

        else:
            self._set_headers(404)
            self.wfile.write(json.dumps({'error': 'Not found'}).encode())


def run(server_class=HTTPServer, handler_class=AuthHandler, port=8000):
    server_address = ('', port)
    httpd = server_class(server_address, handler_class)
    print(f'Starting auth server on port {port}...')
    httpd.serve_forever()

if __name__ == '__main__':
    run()
