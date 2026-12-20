from fastapi import FastAPI, HTTPException, Depends, Header
from pydantic import BaseModel
from src.auth import verify_credentials, issue_jwt_token, issue_refresh_token, rotate_refresh_token, blacklist_token, is_token_blacklisted
from src.persistence import get_user_by_username

app = FastAPI()

class AuthRequest(BaseModel):
    username: str
    password: str

class TokenResponse(BaseModel):
    access_token: str
    refresh_token: str

class RefreshRequest(BaseModel):
    refresh_token: str

class RevokeRequest(BaseModel):
    token: str


@app.post('/authenticate', response_model=TokenResponse)
async def authenticate_user(auth: AuthRequest):
    if not verify_credentials(auth.username, auth.password):
        raise HTTPException(status_code=401, detail='Invalid credentials')
    user = get_user_by_username(auth.username)
    access_token = issue_jwt_token(user.id)
    refresh_token = issue_refresh_token(user.id)
    return TokenResponse(access_token=access_token, refresh_token=refresh_token)


@app.post('/refresh', response_model=TokenResponse)
async def refresh_token(refresh_req: RefreshRequest):
    old_token = refresh_req.refresh_token
    if is_token_blacklisted(old_token):
        raise HTTPException(status_code=401, detail='Refresh token revoked')
    new_token = rotate_refresh_token(old_token)
    if new_token is None:
        raise HTTPException(status_code=401, detail='Invalid refresh token')
    user_id = _get_user_id_by_refresh_token(new_token)
    access_token = issue_jwt_token(user_id)
    return TokenResponse(access_token=access_token, refresh_token=new_token)


def _get_user_id_by_refresh_token(token: str) -> int:
    from src.auth import _get_user_id_by_refresh_token as get_id
    return get_id(token)


@app.post('/revoke')
async def revoke_token(revoke_req: RevokeRequest):
    token = revoke_req.token
    blacklist_token(token)
    return {'detail': 'Token revoked successfully'}
