from fastapi import FastAPI, HTTPException, Depends, status
from fastapi.security import OAuth2PasswordRequestForm
from src.auth import (
    authenticate_user,
    issue_tokens,
    refresh_tokens,
    revoke_token,
    is_token_blacklisted
)
from src.persistence import init_db
import asyncio

app = FastAPI()

@app.on_event("startup")
async def startup_event():
    await init_db()

@app.post("/authenticate")
async def authenticate_user_endpoint(form_data: OAuth2PasswordRequestForm = Depends()):
    user = await authenticate_user(form_data.username, form_data.password)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid username or password"
        )
    tokens = await issue_tokens(user)
    return tokens

@app.post("/refresh")
async def refresh_token_endpoint(refresh_token: str):
    if await is_token_blacklisted(refresh_token):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Refresh token revoked or invalid"
        )
    tokens = await refresh_tokens(refresh_token)
    if tokens is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid refresh token"
        )
    return tokens

@app.post("/revoke")
async def revoke_token_endpoint(token: str):
    await revoke_token(token)
    return {"detail": "Token revoked successfully"}
