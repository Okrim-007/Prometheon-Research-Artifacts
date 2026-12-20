import asyncio
from fastapi import FastAPI, HTTPException, Depends, Request
from pydantic import BaseModel
from src.auth_service import authenticate_user, issue_tokens, refresh_tokens, revoke_token, is_token_blacklisted
from src.persistence import initialize_db

app = FastAPI()


class LoginRequest(BaseModel):
    username: str
    password: str


class TokenResponse(BaseModel):
    access_token: str
    refresh_token: str


class RefreshRequest(BaseModel):
    refresh_token: str


class RevokeRequest(BaseModel):
    token: str


@app.on_event("startup")
async def startup_event():
    # Initialize DB synchronously
    initialize_db()


@app.post("/login", response_model=TokenResponse)
async def login_endpoint(login_req: LoginRequest):
    if not authenticate_user(login_req.username, login_req.password):
        raise HTTPException(status_code=401, detail="Invalid username or password")
    tokens = issue_tokens(login_req.username)
    return tokens


@app.post("/refresh", response_model=TokenResponse)
async def refresh_endpoint(refresh_req: RefreshRequest):
    tokens = refresh_tokens(refresh_req.refresh_token)
    if tokens is None:
        raise HTTPException(status_code=401, detail="Invalid or expired refresh token")
    return tokens


@app.post("/revoke")
async def revoke_token_endpoint(revoke_req: RevokeRequest):
    if is_token_blacklisted(revoke_req.token):
        raise HTTPException(status_code=400, detail="Token already revoked")
    revoke_token(revoke_req.token)
    return {"detail": "Token revoked successfully"}
