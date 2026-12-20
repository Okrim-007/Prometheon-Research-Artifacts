import sqlite3
import hashlib
import hmac
import base64
import json
import time
import os
import threading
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
conn.execute('''
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT UNIQUE NOT NULL,
    password_hash TEXT NOT NULL
)''')

conn.execute('''
CREATE TABLE IF NOT EXISTS refresh_tokens (
    token TEXT PRIMARY KEY,
    user_id INTEGER NOT NULL,
    expires_at INTEGER NOT NULL,
    revoked INTEGER NOT NULL DEFAULT 0,
    FOREIGN KEY(user_id) REFERENCES users(id)
)''')

conn.execute('''
CREATE TABLE IF NOT EXISTS blacklisted_tokens (
    token TEXT PRIMARY KEY,
    expires_at INTEGER NOT NULL
)''')

conn.commit()

lock = threading.Lock()

def hash_password(password: str) -> str:
    salt = b'static_salt_for_demo'
    return hashlib.pbkdf2_hmac('sha256', password.encode(), salt, 100000).hex()

def verify_password(password: str, password_hash: str) -> bool:
    return hmac.compare_digest(hash_password(password), password_hash)

# JWT implementation

def base64url_encode(data: bytes) -> str:
    return base64.urlsafe_b64encode(data).rstrip(b'=').decode('ascii')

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

# Token management

def create_access_token(user_id: int) -> str:
    now = int(time.time())
    payload = {
        'sub': user_id,
        'iat': now,
        'exp': now + ACCESS_TOKEN_EXP
    }
    return jwt_encode(payload, JWT_SECRET)

def create_refresh_token(user_id: int) -> str:
    now = int(time.time())
    payload = {
        'sub': user_id,
        'iat': now,
        'exp': now + REFRESH_TOKEN_EXP,
        'jti': base64url_encode(os.urandom(16))
    }
    token = jwt_encode(payload, JWT_SECRET)
    with lock:
        conn.execute('INSERT INTO refresh_tokens(token, user_id, expires_at, revoked) VALUES (?, ?, ?, 0)',
                     (token, user_id, payload['exp']))
        conn.commit()
    return token

def revoke_refresh_token(token: str) -> None:
    with lock:
        conn.execute('UPDATE refresh_tokens SET revoked=1 WHERE token=?', (token,))
        conn.commit()

def is_refresh_token_revoked(token: str) -> bool:
    cur = conn.execute('SELECT revoked FROM refresh_tokens WHERE token=?', (token,))
    row = cur.fetchone()
    if not row:
        return True
    return row[0] == 1

def blacklist_access_token(token: str, expires_at: int) -> None:
    with lock:
        conn.execute('INSERT OR IGNORE INTO blacklisted_tokens(token, expires_at) VALUES (?, ?)', (token, expires_at))
        conn.commit()

def is_access_token_blacklisted(token: str) -> bool:
    cur = conn.execute('SELECT 1 FROM blacklisted_tokens WHERE token=?', (token,))
    return cur.fetchone() is not None

# Cleanup thread to remove expired blacklisted tokens and refresh tokens

def cleanup_expired_tokens():
    while True:
        now = int(time.time())
        with lock:
            conn.execute('DELETE FROM blacklisted_tokens WHERE expires_at < ?', (now,))
            conn.execute('DELETE FROM refresh_tokens WHERE expires_at < ?', (now,))
            conn.commit()
        time.sleep(600)  # every 10 minutes

cleanup_thread = threading.Thread(target=cleanup_expired_tokens, daemon=True)
cleanup_thread.start()

# HTTP Server

class AuthHandler(BaseHTTPRequestHandler):
    def _send_json(self, data: dict, status=200):
        self.send_response(status)
        self.send_header('Content-Type', 'application/json')
        self.end_headers()
        self.wfile.write(json.dumps(data).encode())

    def do_POST(self):
        length = int(self.headers.get('Content-Length', 0))
        body = self.rfile.read(length).decode()
        data = parse_qs(body)

        if self.path == '/register':
            username = data.get('username', [None])[0]
            password = data.get('password', [None])[0]
            if not username or not password:
                self._send_json({'error': 'username and password required'}, 400)
                return
            password_hash = hash_password(password)
            try:
                with lock:
                    conn.execute('INSERT INTO users(username, password_hash) VALUES (?, ?)', (username, password_hash))
                    conn.commit()
                self._send_json({'message': 'user registered'})
            except sqlite3.IntegrityError:
                self._send_json({'error': 'username already exists'}, 400)

        elif self.path == '/login':
            username = data.get('username', [None])[0]
            password = data.get('password', [None])[0]
            if not username or not password:
                self._send_json({'error': 'username and password required'}, 400)
                return
            cur = conn.execute('SELECT id, password_hash FROM users WHERE username=?', (username,))
            row = cur.fetchone()
            if not row or not verify_password(password, row[1]):
                self._send_json({'error': 'invalid credentials'}, 401)
                return
            user_id = row[0]
            access_token = create_access_token(user_id)
            refresh_token = create_refresh_token(user_id)
            self._send_json({'access_token': access_token, 'refresh_token': refresh_token})

        elif self.path == '/refresh':
            refresh_token = data.get('refresh_token', [None])[0]
            if not refresh_token:
                self._send_json({'error': 'refresh_token required'}, 400)
                return
            payload = jwt_decode(refresh_token, JWT_SECRET)
            if not payload:
                self._send_json({'error': 'invalid refresh token'}, 401)
                return
            if payload.get('exp', 0) < int(time.time()):
                self._send_json({'error': 'refresh token expired'}, 401)
                return
            if is_refresh_token_revoked(refresh_token):
                self._send_json({'error': 'refresh token revoked'}, 401)
                return
            user_id = payload['sub']
            # Rotate refresh token
            revoke_refresh_token(refresh_token)
            new_refresh_token = create_refresh_token(user_id)
            new_access_token = create_access_token(user_id)
            self._send_json({'access_token': new_access_token, 'refresh_token': new_refresh_token})

        elif self.path == '/logout':
            access_token = self.headers.get('Authorization')
            if not access_token or not access_token.startswith('Bearer '):
                self._send_json({'error': 'Authorization header with Bearer token required'}, 401)
                return
            access_token = access_token[7:]
            payload = jwt_decode(access_token, JWT_SECRET)
            if not payload:
                self._send_json({'error': 'invalid access token'}, 401)
                return
            exp = payload.get('exp', 0)
            blacklist_access_token(access_token, exp)
            # Also revoke all refresh tokens for this user
            user_id = payload['sub']
            with lock:
                conn.execute('UPDATE refresh_tokens SET revoked=1 WHERE user_id=?', (user_id,))
                conn.commit()
            self._send_json({'message': 'logged out'})

        else:
            self._send_json({'error': 'not found'}, 404)

    def do_GET(self):
        if self.path == '/protected':
            access_token = self.headers.get('Authorization')
            if not access_token or not access_token.startswith('Bearer '):
                self._send_json({'error': 'Authorization header with Bearer token required'}, 401)
                return
            access_token = access_token[7:]
            if is_access_token_blacklisted(access_token):
                self._send_json({'error': 'token revoked'}, 401)
                return
            payload = jwt_decode(access_token, JWT_SECRET)
            if not payload:
                self._send_json({'error': 'invalid token'}, 401)
                return
            if payload.get('exp', 0) < int(time.time()):
                self._send_json({'error': 'token expired'}, 401)
                return
            user_id = payload['sub']
            cur = conn.execute('SELECT username FROM users WHERE id=?', (user_id,))
            row = cur.fetchone()
            if not row:
                self._send_json({'error': 'user not found'}, 401)
                return
            self._send_json({'message': f'Hello, {row[0]}! This is a protected resource.'})
        else:
            self._send_json({'error': 'not found'}, 404)


def run(server_class=HTTPServer, handler_class=AuthHandler):
    server_address = ('', 8000)
    httpd = server_class(server_address, handler_class)
    print('Starting auth server on http://localhost:8000')
    httpd.serve_forever()

if __name__ == '__main__':
    run()
