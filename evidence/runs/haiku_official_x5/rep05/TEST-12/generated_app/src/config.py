import os
import secrets

JWT_SECRET_KEY = os.environ.get('JWT_SECRET_KEY', secrets.token_urlsafe(32))
JWT_ALGORITHM = 'HS256'
ACCESS_TOKEN_EXPIRY_MINUTES = 15
REFRESH_TOKEN_EXPIRY_DAYS = 7
BCRYPT_ROUNDS = 12
DATABASE_PATH = os.path.join(os.path.expanduser('~'), '.prometheon', 'auth.db')

def get_config():
    return {
        'JWT_SECRET_KEY': JWT_SECRET_KEY,
        'JWT_ALGORITHM': JWT_ALGORITHM,
        'ACCESS_TOKEN_EXPIRY_MINUTES': ACCESS_TOKEN_EXPIRY_MINUTES,
        'REFRESH_TOKEN_EXPIRY_DAYS': REFRESH_TOKEN_EXPIRY_DAYS,
        'BCRYPT_ROUNDS': BCRYPT_ROUNDS,
        'DATABASE_PATH': DATABASE_PATH
    }
