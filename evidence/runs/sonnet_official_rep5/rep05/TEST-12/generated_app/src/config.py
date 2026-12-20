from pathlib import Path

ACCESS_TOKEN_EXPIRY_MINUTES = 15
REFRESH_TOKEN_EXPIRY_DAYS = 7
JWT_SECRET = "your-secret-key-change-in-production"
DATABASE_PATH = Path("auth_system.db")
SERVER_PORT = 8080
