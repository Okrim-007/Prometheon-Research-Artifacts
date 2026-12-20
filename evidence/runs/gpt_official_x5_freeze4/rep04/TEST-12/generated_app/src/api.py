from fastapi import FastAPI, HTTPException, Depends, status
from fastapi.security import OAuth2PasswordRequestForm
from pydantic import BaseModel
from src.auth import verify_credentials, issue_jwt_token, issue_refresh_token, revoke_refresh_token, is_token_blacklisted
import jwt
from jwt import PyJWTError
from datetime import datetime

app = FastAPI()

class TokenResponse(BaseModel):
    access_token: str
    refresh_token: str
    token_type: str = "bearer"

class RefreshRequest(BaseModel):
    refresh_token: str

class LogoutRequest(BaseModel):
    refresh_token: str


@app.post('/login', response_model=TokenResponse)
async def login(form_data: OAuth2PasswordRequestForm = Depends()):
    user = verify_credentials(form_data.username, form_data.password)
    if not user:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail='Invalid username or password')
    access_token = issue_jwt_token(user['id'])
    refresh_token = issue_refresh_token(user['id'])
    return TokenResponse(access_token=access_token, refresh_token=refresh_token)

@app.post('/refresh', response_model=TokenResponse)
async def refresh_token(request: RefreshRequest):
    token = request.refresh_token
    if is_token_blacklisted(token):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail='Refresh token revoked')
    try:
        payload = jwt.decode(token, 'your-very-secret-key', algorithms=['HS256'])
        user_id = int(payload.get('sub'))
    except PyJWTError:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail='Invalid refresh token')

    # Revoke old refresh token
    revoke_refresh_token(token)

    # Issue new tokens
    access_token = issue_jwt_token(user_id)
    new_refresh_token = issue_refresh_token(user_id)

    return TokenResponse(access_token=access_token, refresh_token=new_refresh_token)

@app.post('/logout')
async def logout(request: LogoutRequest):
    token = request.refresh_token
    if is_token_blacklisted(token):
        # Already revoked
        return {'detail': 'Token already revoked'}
    revoke_refresh_token(token)
    return {'detail': 'Logged out successfully'}
