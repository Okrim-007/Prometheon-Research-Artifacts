from pydantic import BaseModel
from datetime import datetime

class User(BaseModel):
    id: int
    username: str
    password_hash: str

class JWTToken(BaseModel):
    token: str
    user_id: int
    expires_at: datetime

class RefreshToken(BaseModel):
    token: str
    user_id: int
    expires_at: datetime
    revoked: bool = False

class BlacklistedToken(BaseModel):
    token: str
    blacklisted_at: datetime
