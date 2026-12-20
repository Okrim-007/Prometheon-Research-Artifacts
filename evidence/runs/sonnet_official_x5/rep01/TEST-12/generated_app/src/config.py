from pathlib import Path
import secrets

ACCESS_TOKEN_EXPIRY_MINUTES = 15
REFRESH_TOKEN_EXPIRY_DAYS = 30

JWT_SECRET = secrets.token_urlsafe(32)

DATA_DIR = Path(__file__).parent.parent / "data"
DATA_DIR.mkdir(exist_ok=True)
DATABASE_PATH = DATA_DIR / "auth.db"

SERVER_HOST = "localhost"
SERVER_PORT = 8080
