import os
from pathlib import Path
from src.crypto_config import CryptoConfig


def read_file(file_path: str) -> bytes:
    with open(file_path, 'rb') as f:
        return f.read()


def write_encrypted_file(file_path: str, salt: bytes, iv: bytes, ciphertext: bytes):
    with open(file_path, 'wb') as f:
        f.write(salt)
        f.write(iv)
        f.write(ciphertext)


def read_encrypted_file(file_path: str) -> tuple[bytes, bytes, bytes]:
    with open(file_path, 'rb') as f:
        salt = f.read(CryptoConfig.SALT_SIZE)
        iv = f.read(CryptoConfig.IV_SIZE)
        ciphertext = f.read()
    
    if len(salt) != CryptoConfig.SALT_SIZE:
        raise ValueError("Invalid encrypted file: salt size mismatch")
    if len(iv) != CryptoConfig.IV_SIZE:
        raise ValueError("Invalid encrypted file: IV size mismatch")
    if len(ciphertext) == 0:
        raise ValueError("Invalid encrypted file: no ciphertext")
    
    return salt, iv, ciphertext
