import hashlib
import os
from src.config import config

def hash_password(password):
    salt = os.urandom(32)
    key = hashlib.pbkdf2_hmac('sha256', password.encode('utf-8'), salt, 100000)
    return salt.hex() + key.hex()

def verify_password(password, password_hash):
    salt = bytes.fromhex(password_hash[:64])
    stored_key = password_hash[64:]
    key = hashlib.pbkdf2_hmac('sha256', password.encode('utf-8'), salt, 100000)
    return key.hex() == stored_key
