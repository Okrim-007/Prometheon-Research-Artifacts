import os
import secrets

JWT_SECRET_KEY = os.getenv('JWT_SECRET_KEY', secrets.token_urlsafe(32))
ACCESS_TOKEN_EXPIRY_MINUTES = 15
REFRESH_TOKEN_EXPIRY_DAYS = 7
BCRYPT_ROUNDS = 12
DB_PATH = os.path.join(os.path.dirname(__file__), '..', 'auth.db')
