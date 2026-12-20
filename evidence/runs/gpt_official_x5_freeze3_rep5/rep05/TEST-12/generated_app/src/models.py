from dataclasses import dataclass
from datetime import datetime

@dataclass
class User:
    username: str
    password_hash: str

@dataclass
class AccessToken:
    token: str
    expires_at: datetime

@dataclass
class RefreshToken:
    token: str
    username: str
    expires_at: datetime

@dataclass
class BlacklistedToken:
    token: str
