from fastapi import FastAPI, HTTPException, Depends, Header
from pydantic import BaseModel
from src.auth import verify_credentials, issue_jwt_token, rotate_refresh_token, is_token_blacklisted, blacklist_token
from src.persistence import get_user_by_username
import jwt
from jwt import PyJWTError
from datetime import datetime

app = FastAPI()

class AuthRequest(BaseModel):
    username: str
    password: str

class TokenResponse(BaseModel):
    access_token: str
    refresh_token: str
    token_type: str = "bearer"

class RefreshRequest(BaseModel):
    refresh_token: str

class RevokeRequest(BaseModel):
    token: str


@app.post('/authenticate', response_model=TokenResponse)
async def authenticate_user(auth: AuthRequest):
    user = verify_credentials(auth.username, auth.password)
    if not user:
        raise HTTPException(status_code=401, detail='Invalid username or password')

    access_token = issue_jwt_token(user['id'])
    refresh_token = rotate_refresh_token('', user['id'])  # '' means no old token to revoke

    return TokenResponse(access_token=access_token, refresh_token=refresh_token)


@app.post('/refresh', response_model=TokenResponse)
async def refresh_token(refresh_req: RefreshRequest):
    token = refresh_req.refresh_token
    if is_token_blacklisted(token):
        raise HTTPException(status_code=401, detail='Refresh token is blacklisted')

    try:
        payload = jwt.decode(token, 'your-very-secret-key', algorithms=['HS256'])
        user_id = int(payload.get('sub'))
    except PyJWTError:
        raise HTTPException(status_code=401, detail='Invalid refresh token')

    new_access_token = issue_jwt_token(user_id)
    new_refresh_token = rotate_refresh_token(token, user_id)

    return TokenResponse(access_token=new_access_token, refresh_token=new_refresh_token)


@app.post('/revoke')
async def revoke_token(revoke_req: RevokeRequest):
    token = revoke_req.token
    blacklist_token(token)
    return {'detail': 'Token revoked successfully'}
