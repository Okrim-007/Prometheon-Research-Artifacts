from dataclasses import dataclass
from datetime import datetime

@dataclass
class User:
    id: int
    username: str
    password_hash: str

@dataclass
class AccessToken:
    token: str
    expires_at: datetime

@dataclass
class RefreshToken:
    token: str
    user_id: int
    issued_at: datetime
    revoked: bool

@dataclass
class BlacklistedToken:
    token: str
    blacklisted_at: datetime
