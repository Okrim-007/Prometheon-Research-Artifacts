from datetime import datetime
from src.models import UserModel, RefreshTokenModel, BlacklistedTokenModel
from src.crypto import hash_password, verify_password, hash_token
from src.jwt_handler import generate_access_token, generate_refresh_token, verify_token, extract_claims

class AuthService:
    @staticmethod
    def register(username: str, password: str) -> dict:
        existing_user = UserModel.get_by_username(username)
        if existing_user:
            return {"success": False, "error": "Username already exists"}
        
        password_hash = hash_password(password)
        user_id = UserModel.create(username, password_hash)
        
        return {"success": True, "user_id": user_id, "username": username}
    
    @staticmethod
    def login(username: str, password: str) -> dict:
        user = UserModel.get_by_username(username)
        if not user:
            return {"success": False, "error": "Invalid credentials"}
        
        if not verify_password(password, user["password_hash"]):
            return {"success": False, "error": "Invalid credentials"}
        
        access_token = generate_access_token(user["id"], user["username"])
        refresh_token, expires_at = generate_refresh_token(user["id"])
        
        token_hash = hash_token(refresh_token)
        RefreshTokenModel.create(user["id"], token_hash, expires_at)
        
        return {
            "success": True,
            "access_token": access_token,
            "refresh_token": refresh_token,
            "user_id": user["id"],
            "username": user["username"]
        }
    
    @staticmethod
    def refresh(refresh_token: str) -> dict:
        token_hash = hash_token(refresh_token)
        token_record = RefreshTokenModel.get_by_token_hash(token_hash)
        
        if not token_record:
            return {"success": False, "error": "Invalid refresh token"}
        
        expires_at = datetime.fromisoformat(token_record["expires_at"])
        if datetime.utcnow() > expires_at:
            RefreshTokenModel.delete_by_token_hash(token_hash)
            return {"success": False, "error": "Refresh token expired"}
        
        user = UserModel.get_by_id(token_record["user_id"])
        if not user:
            return {"success": False, "error": "User not found"}
        
        access_token = generate_access_token(user["id"], user["username"])
        
        return {
            "success": True,
            "access_token": access_token
        }
    
    @staticmethod
    def revoke(refresh_token: str) -> dict:
        token_hash = hash_token(refresh_token)
        token_record = RefreshTokenModel.get_by_token_hash(token_hash)
        
        if not token_record:
            return {"success": False, "error": "Invalid refresh token"}
        
        RefreshTokenModel.delete_by_token_hash(token_hash)
        
        return {"success": True, "message": "Token revoked successfully"}
    
    @staticmethod
    def validate_access_token(access_token: str) -> dict:
        if not verify_token(access_token):
            return {"success": False, "error": "Invalid or expired token"}
        
        claims = extract_claims(access_token)
        jti = claims.get("jti")
        
        if jti and BlacklistedTokenModel.is_blacklisted(jti):
            return {"success": False, "error": "Token has been revoked"}
        
        return {
            "success": True,
            "user_id": claims.get("sub"),
            "username": claims.get("username")
        }
