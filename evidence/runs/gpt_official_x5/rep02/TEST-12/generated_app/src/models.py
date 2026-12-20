from pydantic import BaseModel
from datetime import datetime

class User(BaseModel):
    id: int
    username: str
    password_hash: str

class JWTToken(BaseModel):
    token: str
    user_id: int
    issued_at: datetime
    expires_at: datetime

class RefreshToken(BaseModel):
    token: str
    user_id: int
    issued_at: datetime
    expires_at: datetime

class BlacklistedToken(BaseModel):
    token: str
    blacklisted_at: datetime
