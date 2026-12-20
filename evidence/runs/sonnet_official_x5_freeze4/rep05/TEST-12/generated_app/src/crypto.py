import hashlib
import secrets
import base64

def hash_password(password: str, salt: str) -> str:
    """Hash a password with the given salt using SHA-256."""
    return hashlib.sha256((password + salt).encode()).hexdigest()

def verify_password(password: str, salt: str, password_hash: str) -> bool:
    """Verify a password against a hash."""
    return hash_password(password, salt) == password_hash

def hash_token(token: str) -> str:
    """Hash a token using SHA-256."""
    return hashlib.sha256(token.encode()).hexdigest()

def generate_token_id() -> str:
    """Generate a unique token identifier (JTI)."""
    return secrets.token_urlsafe(32)
