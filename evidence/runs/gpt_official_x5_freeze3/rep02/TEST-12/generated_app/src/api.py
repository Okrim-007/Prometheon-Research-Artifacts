from fastapi import FastAPI, HTTPException, Depends, Header
from pydantic import BaseModel
from src.auth_service import authenticate_user, refresh_tokens, blacklist_token, validate_token

app = FastAPI()

class LoginRequest(BaseModel):
    username: str
    password: str

class TokenResponse(BaseModel):
    access_token: str
    refresh_token: str

class RefreshRequest(BaseModel):
    refresh_token: str

class LogoutRequest(BaseModel):
    token: str

@app.post('/login', response_model=TokenResponse)
def login_endpoint(request: LoginRequest):
    tokens = authenticate_user(request.username, request.password)
    if not tokens:
        raise HTTPException(status_code=401, detail='Invalid username or password')
    access_token, refresh_token = tokens
    return TokenResponse(access_token=access_token, refresh_token=refresh_token)

@app.post('/refresh', response_model=TokenResponse)
def refresh_endpoint(request: RefreshRequest):
    tokens = refresh_tokens(request.refresh_token)
    if not tokens:
        raise HTTPException(status_code=401, detail='Invalid or expired refresh token')
    access_token, refresh_token = tokens
    return TokenResponse(access_token=access_token, refresh_token=refresh_token)

@app.post('/logout')
def logout_endpoint(request: LogoutRequest):
    if not validate_token(request.token):
        raise HTTPException(status_code=401, detail='Invalid or expired token')
    blacklist_token(request.token)
    return {'detail': 'Token blacklisted successfully'}
