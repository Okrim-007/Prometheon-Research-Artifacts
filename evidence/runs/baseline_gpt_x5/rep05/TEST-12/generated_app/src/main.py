import sqlite3
import hashlib
import hmac
import base64
import json
import time
import secrets
from http.server import HTTPServer, BaseHTTPRequestHandler
from urllib.parse import parse_qs

# Constants
JWT_SECRET = b'supersecretkeyforjwt'
JWT_ALGORITHM = 'HS256'
ACCESS_TOKEN_EXP = 300  # 5 minutes
REFRESH_TOKEN_EXP = 3600 * 24 * 7  # 7 days

DB_PATH = 'auth.db'

# Database setup
conn = sqlite3.connect(DB_PATH, check_same_thread=False)
c = conn.cursor()
c.execute('''
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT UNIQUE NOT NULL,
    password_hash TEXT NOT NULL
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
    token TEXT PRIMARY KEY,
    expires_at INTEGER NOT NULL
)''')
conn.commit()

# Utility functions

def hash_password(password: str) -> str:
    salt = b'static_salt_for_demo'  # In production use per-user salt
    return hashlib.pbkdf2_hmac('sha256', password.encode(), salt, 100000).hex()

def verify_password(password: str, password_hash: str) -> bool:
    return hmac.compare_digest(hash_password(password), password_hash)

# JWT implementation (HS256)

def base64url_encode(data: bytes) -> str:
    return base64.urlsafe_b64encode(data).rstrip(b'=').decode('utf-8')

def base64url_decode(data: str) -> bytes:
    padding = '=' * (-len(data) % 4)
    return base64.urlsafe_b64decode(data + padding)

def jwt_encode(payload: dict, secret: bytes) -> str:
    header = {'alg': 'HS256', 'typ': 'JWT'}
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
        'exp': now + ACCESS_TOKEN_EXP,
        'type': 'access'
    }
    return jwt_encode(payload, JWT_SECRET)

def create_refresh_token(user_id: int) -> str:
    token = secrets.token_urlsafe(32)
    expires_at = int(time.time()) + REFRESH_TOKEN_EXP
    c.execute('INSERT INTO refresh_tokens (token, user_id, expires_at, revoked) VALUES (?, ?, ?, 0)',
              (token, user_id, expires_at))
    conn.commit()
    return token

def revoke_refresh_token(token: str) -> None:
    c.execute('UPDATE refresh_tokens SET revoked=1 WHERE token=?', (token,))
    conn.commit()

def is_refresh_token_valid(token: str) -> bool:
    now = int(time.time())
    c.execute('SELECT revoked, expires_at FROM refresh_tokens WHERE token=?', (token,))
    row = c.fetchone()
    if not row:
        return False
    revoked, expires_at = row
    if revoked or expires_at < now:
        return False
    return True

def get_user_id_from_refresh_token(token: str) -> int | None:
    c.execute('SELECT user_id FROM refresh_tokens WHERE token=?', (token,))
    row = c.fetchone()
    if row:
        return row[0]
    return None

def blacklist_token(token: str, expires_at: int) -> None:
    c.execute('INSERT OR IGNORE INTO blacklisted_tokens (token, expires_at) VALUES (?, ?)', (token, expires_at))
    conn.commit()

def is_token_blacklisted(token: str) -> bool:
    now = int(time.time())
    c.execute('DELETE FROM blacklisted_tokens WHERE expires_at < ?', (now,))
    conn.commit()
    c.execute('SELECT 1 FROM blacklisted_tokens WHERE token=?', (token,))
    return c.fetchone() is not None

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
                c.execute('INSERT INTO users (username, password_hash) VALUES (?, ?)', (username, password_hash))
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
            c.execute('SELECT id, password_hash FROM users WHERE username=?', (username,))
            row = c.fetchone()
            if not row or not verify_password(password, row[1]):
                self._send_json({'error': 'invalid credentials'}, 401)
                return
            user_id = row[0]
            access_token = create_access_token(user_id)
            refresh_token = create_refresh_token(user_id)
            self._send_json({'access_token': access_token, 'refresh_token': refresh_token})

        elif self.path == '/refresh':
            refresh_token = data.get('refresh_token', [None])[0]
            if not refresh_token or not is_refresh_token_valid(refresh_token):
                self._send_json({'error': 'invalid refresh token'}, 401)
                return
            user_id = get_user_id_from_refresh_token(refresh_token)
            if user_id is None:
                self._send_json({'error': 'invalid refresh token'}, 401)
                return
            # Rotate refresh token
            revoke_refresh_token(refresh_token)
            new_refresh_token = create_refresh_token(user_id)
            new_access_token = create_access_token(user_id)
            self._send_json({'access_token': new_access_token, 'refresh_token': new_refresh_token})

        elif self.path == '/logout':
            access_token = self.headers.get('Authorization')
            if not access_token or not access_token.startswith('Bearer '):
                self._send_json({'error': 'missing access token'}, 401)
                return
            access_token = access_token[len('Bearer '):]
            payload = jwt_decode(access_token, JWT_SECRET)
            if not payload or payload.get('type') != 'access':
                self._send_json({'error': 'invalid access token'}, 401)
                return
            exp = payload.get('exp', 0)
            blacklist_token(access_token, exp)
            # Also revoke all refresh tokens for this user
            user_id = payload.get('sub')
            c.execute('UPDATE refresh_tokens SET revoked=1 WHERE user_id=?', (user_id,))
            conn.commit()
            self._send_json({'message': 'logged out'})

        else:
            self._send_json({'error': 'not found'}, 404)

    def do_GET(self):
        if self.path == '/protected':
            access_token = self.headers.get('Authorization')
            if not access_token or not access_token.startswith('Bearer '):
                self._send_json({'error': 'missing access token'}, 401)
                return
            access_token = access_token[len('Bearer '):]
            if is_token_blacklisted(access_token):
                self._send_json({'error': 'token revoked'}, 401)
                return
            payload = jwt_decode(access_token, JWT_SECRET)
            if not payload or payload.get('type') != 'access':
                self._send_json({'error': 'invalid access token'}, 401)
                return
            now = int(time.time())
            if payload.get('exp', 0) < now:
                self._send_json({'error': 'token expired'}, 401)
                return
            user_id = payload.get('sub')
            c.execute('SELECT username FROM users WHERE id=?', (user_id,))
            row = c.fetchone()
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
