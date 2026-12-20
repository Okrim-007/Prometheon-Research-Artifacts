from fastapi import FastAPI, HTTPException, Depends, status
from fastapi.security import OAuth2PasswordRequestForm
from pydantic import BaseModel
from src.auth import authenticate_user, create_access_token, create_refresh_token, verify_refresh_token, revoke_token
from src.models import JWTToken

app = FastAPI()

class TokenRefreshRequest(BaseModel):
    refresh_token: str

class TokenRevokeRequest(BaseModel):
    refresh_token: str

@app.post("/login", response_model=JWTToken)
async def login(form_data: OAuth2PasswordRequestForm = Depends()):
    user = authenticate_user(form_data.username, form_data.password)
    if not user:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid username or password")
    access_token_data = create_access_token(user.id)
    refresh_token = create_refresh_token(user.id)
    return {
        "access_token": access_token_data["access_token"],
        "token_type": access_token_data["token_type"],
        "expires_at": access_token_data["expires_at"]
    }

@app.post("/refresh", response_model=JWTToken)
async def refresh_token(request: TokenRefreshRequest):
    user_id = verify_refresh_token(request.refresh_token)
    if not user_id:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid or expired refresh token")
    # Revoke old refresh token
    revoke_token(request.refresh_token)
    # Issue new tokens
    access_token_data = create_access_token(user_id)
    new_refresh_token = create_refresh_token(user_id)
    return {
        "access_token": access_token_data["access_token"],
        "token_type": access_token_data["token_type"],
        "expires_at": access_token_data["expires_at"]
    }

@app.post("/revoke")
async def revoke_token_endpoint(request: TokenRevokeRequest):
    revoke_token(request.refresh_token)
    return {"detail": "Refresh token revoked"}
