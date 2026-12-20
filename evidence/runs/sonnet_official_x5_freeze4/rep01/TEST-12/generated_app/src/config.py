import os
import secrets
from pathlib import Path

class Config:
    BASE_DIR = Path(__file__).parent.parent
    DB_PATH = BASE_DIR / "auth_system.db"
    SECRET_KEY_FILE = BASE_DIR / ".secret_key"
    
    ACCESS_TOKEN_EXPIRY_MINUTES = 15
    REFRESH_TOKEN_EXPIRY_DAYS = 7
    
    HOST = "localhost"
    PORT = 8000
    
    @classmethod
    def get_secret_key(cls):
        if cls.SECRET_KEY_FILE.exists():
            with open(cls.SECRET_KEY_FILE, 'r') as f:
                return f.read().strip()
        else:
            secret_key = secrets.token_hex(32)
            with open(cls.SECRET_KEY_FILE, 'w') as f:
                f.write(secret_key)
            return secret_key
