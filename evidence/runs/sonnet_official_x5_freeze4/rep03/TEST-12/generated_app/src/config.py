import os
from pathlib import Path
import secrets

BASE_DIR = Path(__file__).parent.parent
DATA_DIR = BASE_DIR / "data"
DATA_DIR.mkdir(exist_ok=True)

SECRET_FILE = DATA_DIR / ".jwt_secret"

if SECRET_FILE.exists():
    JWT_SECRET = SECRET_FILE.read_text().strip()
else:
    JWT_SECRET = secrets.token_urlsafe(32)
    SECRET_FILE.write_text(JWT_SECRET)
    print(f"Generated new JWT secret and saved to {SECRET_FILE}")

ACCESS_TOKEN_EXPIRY_MINUTES = 15
REFRESH_TOKEN_EXPIRY_DAYS = 30

DATABASE_PATH = DATA_DIR / "auth.db"

SERVER_HOST = "localhost"
SERVER_PORT = 8080
