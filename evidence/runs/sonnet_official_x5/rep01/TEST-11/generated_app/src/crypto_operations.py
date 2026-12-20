import os
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives import padding
from src.crypto_config import CryptoConfig


def derive_key(password: str, salt: bytes) -> bytes:
    kdf = PBKDF2HMAC(
        algorithm=hashes.SHA256(),
        length=CryptoConfig.KEY_SIZE,
        salt=salt,
        iterations=CryptoConfig.PBKDF2_ITERATIONS
    )
    return kdf.derive(password.encode('utf-8'))


def generate_salt() -> bytes:
    return os.urandom(CryptoConfig.SALT_SIZE)


def generate_iv() -> bytes:
    return os.urandom(CryptoConfig.IV_SIZE)


def encrypt_data(plaintext: bytes, key: bytes, iv: bytes) -> bytes:
    padder = padding.PKCS7(CryptoConfig.BLOCK_SIZE * 8).padder()
    padded_data = padder.update(plaintext) + padder.finalize()
    
    cipher = Cipher(algorithms.AES(key), modes.CBC(iv))
    encryptor = cipher.encryptor()
    ciphertext = encryptor.update(padded_data) + encryptor.finalize()
    return ciphertext


def decrypt_data(ciphertext: bytes, key: bytes, iv: bytes) -> bytes:
    cipher = Cipher(algorithms.AES(key), modes.CBC(iv))
    decryptor = cipher.decryptor()
    padded_plaintext = decryptor.update(ciphertext) + decryptor.finalize()
    
    unpadder = padding.PKCS7(CryptoConfig.BLOCK_SIZE * 8).unpadder()
    plaintext = unpadder.update(padded_plaintext) + unpadder.finalize()
    return plaintext
