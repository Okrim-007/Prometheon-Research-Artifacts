from fastapi import FastAPI, HTTPException, Depends, status
from fastapi.security import OAuth2PasswordRequestForm
from pydantic import BaseModel
from src.auth import verify_credentials, issue_access_token, issue_refresh_token, revoke_refresh_token, is_token_blacklisted
from src.persistence import get_refresh_token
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


@app.post("/login", response_model=TokenResponse)
async def login(form_data: OAuth2PasswordRequestForm = Depends()):
    username = form_data.username
    password = form_data.password
    if not verify_credentials(username, password):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid username or password")
    # get user id
    from src.persistence import get_user_by_username
    user = get_user_by_username(username)
    if not user:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid username or password")
    access_token = issue_access_token(user.id)
    refresh_token = issue_refresh_token(user.id)
    return TokenResponse(access_token=access_token, refresh_token=refresh_token)


@app.post("/refresh", response_model=TokenResponse)
async def refresh_token(req: RefreshRequest):
    token_str = req.refresh_token
    if is_token_blacklisted(token_str):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Refresh token revoked")
    try:
        payload = jwt.decode(token_str, 'your_jwt_secret_key', algorithms=['HS256'])
        user_id = int(payload.get('sub'))
    except PyJWTError:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid refresh token")

    stored_token = get_refresh_token(token_str)
    if not stored_token or stored_token.revoked:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Refresh token revoked or not found")

    # Revoke old refresh token
    revoke_refresh_token(token_str)

    # Issue new tokens
    access_token = issue_access_token(user_id)
    new_refresh_token = issue_refresh_token(user_id)

    return TokenResponse(access_token=access_token, refresh_token=new_refresh_token)


@app.post("/logout")
async def logout(req: LogoutRequest):
    token_str = req.refresh_token
    revoke_refresh_token(token_str)
    return {"detail": "Logged out successfully"}
