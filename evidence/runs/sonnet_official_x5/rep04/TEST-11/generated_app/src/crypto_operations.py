import hashlib
import os
from Crypto.Cipher import AES
from Crypto.Protocol.KDF import PBKDF2
from Crypto.Util.Padding import pad, unpad
from src.crypto_config import CryptoConfig


def generate_salt():
    return os.urandom(CryptoConfig.SALT_SIZE)


def generate_iv():
    return os.urandom(CryptoConfig.IV_SIZE)


def derive_key(password: str, salt: bytes) -> bytes:
    return PBKDF2(
        password,
        salt,
        dkLen=CryptoConfig.KEY_SIZE,
        count=CryptoConfig.PBKDF2_ITERATIONS,
        hmac_hash_module=hashlib.sha256
    )


def encrypt_data(plaintext: bytes, key: bytes, iv: bytes) -> bytes:
    cipher = AES.new(key, AES.MODE_CBC, iv)
    padded_data = pad(plaintext, CryptoConfig.BLOCK_SIZE)
    return cipher.encrypt(padded_data)


def decrypt_data(ciphertext: bytes, key: bytes, iv: bytes) -> bytes:
    cipher = AES.new(key, AES.MODE_CBC, iv)
    padded_plaintext = cipher.decrypt(ciphertext)
    return unpad(padded_plaintext, CryptoConfig.BLOCK_SIZE)
