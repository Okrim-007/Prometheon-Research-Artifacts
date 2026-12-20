import os
from pathlib import Path
import secrets

# Token expiry settings
ACCESS_TOKEN_EXPIRY_MINUTES = 15
REFRESH_TOKEN_EXPIRY_DAYS = 30

# JWT secret key - generate on first run
SECRET_FILE = Path(__file__).parent.parent / '.jwt_secret'
if SECRET_FILE.exists():
    JWT_SECRET = SECRET_FILE.read_text().strip()
else:
    JWT_SECRET = secrets.token_urlsafe(32)
    SECRET_FILE.write_text(JWT_SECRET)
    print(f"Generated new JWT secret and saved to {SECRET_FILE}")

# Database configuration
DATABASE_PATH = Path(__file__).parent.parent / 'auth.db'

# Server configuration
SERVER_HOST = 'localhost'
SERVER_PORT = 8080
