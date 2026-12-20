import hashlib
import secrets
import base64

def hash_password(password: str) -> str:
    salt = secrets.token_bytes(32)
    pwd_hash = hashlib.pbkdf2_hmac('sha256', password.encode('utf-8'), salt, 100000)
    return base64.b64encode(salt + pwd_hash).decode('utf-8')

def verify_password(password: str, password_hash: str) -> bool:
    decoded = base64.b64decode(password_hash.encode('utf-8'))
    salt = decoded[:32]
    stored_hash = decoded[32:]
    pwd_hash = hashlib.pbkdf2_hmac('sha256', password.encode('utf-8'), salt, 100000)
    return pwd_hash == stored_hash

def hash_token(token: str) -> str:
    return hashlib.sha256(token.encode('utf-8')).hexdigest()

def generate_token_id() -> str:
    return secrets.token_urlsafe(32)
