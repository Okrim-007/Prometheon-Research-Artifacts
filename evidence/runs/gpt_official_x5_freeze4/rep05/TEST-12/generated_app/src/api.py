from fastapi import FastAPI, HTTPException, Depends, status
from pydantic import BaseModel
from src.auth import authenticate_user, issue_access_token, issue_refresh_token, verify_refresh_token, revoke_refresh_token
from src.persistence import create_tables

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


class RevokeRequest(BaseModel):
    refresh_token: str


@app.on_event("startup")
async def startup_event():
    create_tables()


@app.post("/login", response_model=TokenResponse)
async def login_endpoint(request: LoginRequest):
    user = authenticate_user(request.username, request.password)
    if not user:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid username or password")
    access_token = issue_access_token(user['id'])
    refresh_token = issue_refresh_token(user['id'])
    return TokenResponse(access_token=access_token, refresh_token=refresh_token)


@app.post("/refresh", response_model=TokenResponse)
async def refresh_token_endpoint(request: RefreshRequest):
    user_id = verify_refresh_token(request.refresh_token)
    if not user_id:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid or expired refresh token")
    # Revoke old refresh token
    revoke_refresh_token(request.refresh_token)
    # Issue new tokens
    access_token = issue_access_token(user_id)
    refresh_token = issue_refresh_token(user_id)
    return TokenResponse(access_token=access_token, refresh_token=refresh_token)


@app.post("/revoke")
async def revoke_token_endpoint(request: RevokeRequest):
    revoke_refresh_token(request.refresh_token)
    return {"detail": "Refresh token revoked"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)
