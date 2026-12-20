from datetime import datetime
from src.models import BlacklistedTokenModel

def cleanup_expired_tokens():
    deleted_count = BlacklistedTokenModel.delete_expired()
    return deleted_count
