import os
from pathlib import Path

JWT_SECRET = os.environ.get('JWT_SECRET', 'dev-secret-change-in-production')
ACCESS_TOKEN_EXPIRY_MINUTES = 15
REFRESH_TOKEN_EXPIRY_DAYS = 30
DATABASE_PATH = Path('data/auth.db')
