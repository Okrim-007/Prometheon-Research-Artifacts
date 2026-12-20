import os
import secrets
from pathlib import Path

class Config:
    def __init__(self):
        self.data_dir = Path(os.getenv('LOCALAPPDATA', '.')) / 'prometheon_auth'
        self.data_dir.mkdir(parents=True, exist_ok=True)
        
        self.db_path = self.data_dir / 'auth.db'
        self.secret_file = self.data_dir / 'jwt_secret.key'
        
        if not self.secret_file.exists():
            secret = secrets.token_urlsafe(64)
            self.secret_file.write_text(secret)
        
        self.jwt_secret = self.secret_file.read_text().strip()
        self.access_token_lifetime = 15 * 60  # 15 minutes in seconds
        self.refresh_token_lifetime = 7 * 24 * 60 * 60  # 7 days in seconds
        self.bcrypt_rounds = 12

config = Config()
