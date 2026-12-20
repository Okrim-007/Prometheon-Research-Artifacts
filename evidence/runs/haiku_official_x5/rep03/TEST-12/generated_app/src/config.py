import os
from pathlib import Path

JWT_SECRET_KEY = os.getenv('JWT_SECRET_KEY', 'dev-secret-key-change-in-production')
ACCESS_TOKEN_EXPIRY_MINUTES = 15
REFRESH_TOKEN_EXPIRY_DAYS = 7
BCRYPT_ROUNDS = 12
DB_PATH = Path.home() / 'prometheon_auth.db'
