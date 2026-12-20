from fastapi import FastAPI, HTTPException, Depends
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

class BlacklistRequest(BaseModel):
    token: str

@app.post('/login', response_model=TokenResponse)
async def login_endpoint(request: LoginRequest):
    tokens = authenticate_user(request.username, request.password)
    if tokens is None:
        raise HTTPException(status_code=401, detail='Invalid username or password')
    return tokens

@app.post('/refresh', response_model=TokenResponse)
async def refresh_endpoint(request: RefreshRequest):
    tokens = refresh_tokens(request.refresh_token)
    if tokens is None:
        raise HTTPException(status_code=401, detail='Invalid or expired refresh token')
    return tokens

@app.post('/blacklist')
async def blacklist_endpoint(request: BlacklistRequest):
    if not validate_token(request.token):
        raise HTTPException(status_code=400, detail='Invalid token')
    blacklist_token(request.token)
    return {'detail': 'Token blacklisted successfully'}
