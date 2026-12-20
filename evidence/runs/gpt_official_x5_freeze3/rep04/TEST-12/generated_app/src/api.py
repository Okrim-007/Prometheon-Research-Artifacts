from fastapi import FastAPI, HTTPException, Depends, Header
from pydantic import BaseModel
from src.auth import authenticate_user, issue_access_token, issue_refresh_token, validate_access_token, rotate_refresh_token, blacklist_token
from src.models import User

app = FastAPI()

class LoginRequest(BaseModel):
    username: str
    password: str

class TokenResponse(BaseModel):
    access_token: str
    refresh_token: str
    token_type: str = "bearer"

class RefreshRequest(BaseModel):
    refresh_token: str

class LogoutRequest(BaseModel):
    token: str

@app.post("/login", response_model=TokenResponse)
async def login_endpoint(request: LoginRequest):
    user = authenticate_user(request.username, request.password)
    if not user:
        raise HTTPException(status_code=401, detail="Invalid username or password")
    access_token = issue_access_token(user)
    refresh_token = issue_refresh_token(user)
    return TokenResponse(access_token=access_token, refresh_token=refresh_token)

@app.post("/refresh", response_model=TokenResponse)
async def refresh_token_endpoint(request: RefreshRequest):
    new_refresh_token = rotate_refresh_token(request.refresh_token)
    if not new_refresh_token:
        raise HTTPException(status_code=401, detail="Invalid or expired refresh token")
    # Extract user from new refresh token
    user = validate_access_token(issue_access_token_from_refresh(new_refresh_token))
    if not user:
        raise HTTPException(status_code=401, detail="User not found")
    access_token = issue_access_token(user)
    return TokenResponse(access_token=access_token, refresh_token=new_refresh_token)

# Helper to issue access token from refresh token payload
from jwt import decode as jwt_decode, InvalidTokenError
from src.auth import JWT_SECRET, JWT_ALGORITHM, get_user_by_username

def issue_access_token_from_refresh(refresh_token: str) -> str | None:
    try:
        payload = jwt_decode(refresh_token, JWT_SECRET, algorithms=[JWT_ALGORITHM])
        username = payload.get('sub')
        if not username:
            return None
        user = get_user_by_username(username)
        if not user:
            return None
        return issue_access_token(user)
    except InvalidTokenError:
        return None

@app.post("/logout")
async def logout_endpoint(request: LogoutRequest):
    # Blacklist the provided token
    blacklist_token(request.token)
    return {"detail": "Token blacklisted successfully"}
