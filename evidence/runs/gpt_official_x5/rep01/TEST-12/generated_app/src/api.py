from fastapi import FastAPI, HTTPException, Depends, status
from fastapi.security import OAuth2PasswordRequestForm
from src.auth import authenticate_user, issue_access_token, issue_refresh_token, verify_refresh_token, revoke_refresh_token, is_token_blacklisted
from pydantic import BaseModel

app = FastAPI()

class TokenResponse(BaseModel):
    access_token: str
    refresh_token: str
    token_type: str = "bearer"


@app.post('/login', response_model=TokenResponse)
async def login(form_data: OAuth2PasswordRequestForm = Depends()):
    is_auth = await authenticate_user(form_data.username, form_data.password)
    if not is_auth:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail='Invalid credentials')
    user = await authenticate_user(form_data.username, form_data.password)
    # We need user id for tokens
    from src.persistence import get_user_by_username
    user_obj = await get_user_by_username(form_data.username)
    access_token = await issue_access_token(user_obj.id)
    refresh_token = await issue_refresh_token(user_obj.id)
    return TokenResponse(access_token=access_token, refresh_token=refresh_token)


class RefreshRequest(BaseModel):
    refresh_token: str


@app.post('/refresh_token', response_model=TokenResponse)
async def refresh_token(req: RefreshRequest):
    user_id = await verify_refresh_token(req.refresh_token)
    if user_id is None:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail='Invalid or expired refresh token')
    # Revoke old refresh token
    await revoke_refresh_token(req.refresh_token)
    # Issue new tokens
    access_token = await issue_access_token(user_id)
    refresh_token = await issue_refresh_token(user_id)
    return TokenResponse(access_token=access_token, refresh_token=refresh_token)


class LogoutRequest(BaseModel):
    refresh_token: str


@app.post('/logout')
async def logout(req: LogoutRequest):
    # Revoke refresh token and blacklist it
    await revoke_refresh_token(req.refresh_token)
    return {'detail': 'Logged out successfully'}
