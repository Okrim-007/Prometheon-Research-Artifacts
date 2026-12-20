import hashlib
import secrets
import base64

def hash_password(password: str) -> str:
    salt = secrets.token_bytes(32)
    pwdhash = hashlib.pbkdf2_hmac('sha256', password.encode('utf-8'), salt, 100000)
    return base64.b64encode(salt + pwdhash).decode('utf-8')

def verify_password(password: str, password_hash: str) -> bool:
    decoded = base64.b64decode(password_hash.encode('utf-8'))
    salt = decoded[:32]
    stored_hash = decoded[32:]
    pwdhash = hashlib.pbkdf2_hmac('sha256', password.encode('utf-8'), salt, 100000)
    return pwdhash == stored_hash

def hash_token(token: str) -> str:
    return hashlib.sha256(token.encode('utf-8')).hexdigest()
