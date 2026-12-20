import os
import secrets
from pathlib import Path

ACCESS_TOKEN_EXPIRATION = 15 * 60
REFRESH_TOKEN_EXPIRATION = 7 * 24 * 60 * 60

CONFIG_DIR = Path.home() / '.auth_app'
CONFIG_DIR.mkdir(exist_ok=True)

SECRET_KEY_FILE = CONFIG_DIR / 'secret.key'
if not SECRET_KEY_FILE.exists():
    SECRET_KEY = secrets.token_hex(32)
    SECRET_KEY_FILE.write_text(SECRET_KEY)
else:
    SECRET_KEY = SECRET_KEY_FILE.read_text().strip()

DATABASE_PATH = CONFIG_DIR / 'auth.db'
