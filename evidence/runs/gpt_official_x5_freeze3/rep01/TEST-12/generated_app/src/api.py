from fastapi import FastAPI, HTTPException, Depends, status
from pydantic import BaseModel
from datetime import datetime

from src.auth import authenticate_user, issue_access_token, issue_refresh_token, verify_refresh_token, revoke_refresh_token
from src.persistence import initialize_database

app = FastAPI()

initialize_database()

class LoginRequest(BaseModel):
    username: str
    password: str

class TokenResponse(BaseModel):
    access_token: str
    refresh_token: str
    token_type: str = "bearer"

class RefreshRequest(BaseModel):
    refresh_token: str

class RevokeRequest(BaseModel):
    refresh_token: str


@app.post("/login", response_model=TokenResponse)
def login_endpoint(request: LoginRequest):
    user_id = authenticate_user(request.username, request.password)
    if user_id is None:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid credentials")
    access_token = issue_access_token(user_id)
    refresh_token = issue_refresh_token(user_id)
    return TokenResponse(access_token=access_token, refresh_token=refresh_token)


@app.post("/refresh", response_model=TokenResponse)
def refresh_token_endpoint(request: RefreshRequest):
    user_id = verify_refresh_token(request.refresh_token)
    if user_id is None:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid or expired refresh token")
    # Revoke old refresh token
    revoke_refresh_token(request.refresh_token)
    # Issue new tokens
    access_token = issue_access_token(user_id)
    refresh_token = issue_refresh_token(user_id)
    return TokenResponse(access_token=access_token, refresh_token=refresh_token)


@app.post("/revoke")
def revoke_token_endpoint(request: RevokeRequest):
    user_id = verify_refresh_token(request.refresh_token)
    if user_id is None:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid or expired refresh token")
    revoke_refresh_token(request.refresh_token)
    return {"detail": "Refresh token revoked"}
