import os

JWT_SECRET = os.getenv('JWT_SECRET', 'dev-secret-key-change-in-production')
JWT_ALGORITHM = 'HS256'
ACCESS_TOKEN_EXPIRY_MINUTES = 15
REFRESH_TOKEN_EXPIRY_DAYS = 7
DB_PATH = os.path.join(os.path.expanduser('~'), '.prometheon_auth.db')
BCRYPT_ROUNDS = 12
