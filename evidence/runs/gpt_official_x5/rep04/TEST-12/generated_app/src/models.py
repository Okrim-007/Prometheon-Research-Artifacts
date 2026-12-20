from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class User(BaseModel):
    id: int
    username: str
    hashed_password: str

class JWTToken(BaseModel):
    access_token: str
    token_type: str = "bearer"
    expires_at: datetime

class RefreshToken(BaseModel):
    token: str
    user_id: int
    expires_at: datetime
    revoked: bool = False

class BlacklistedToken(BaseModel):
    token: str
    blacklisted_at: datetime
