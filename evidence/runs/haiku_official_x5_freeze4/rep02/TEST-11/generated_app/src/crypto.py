import os
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.backends import default_backend

def derive_key(password: bytes, salt: bytes) -> bytes:
    """Derive a 32-byte key from password using PBKDF2-SHA256."""
    kdf = PBKDF2(
        algorithm=hashes.SHA256(),
        length=32,
        salt=salt,
        iterations=100000,
        backend=default_backend()
    )
    return kdf.derive(password)

def encrypt_data(plaintext: bytes, key: bytes, nonce: bytes) -> bytes:
    """Encrypt plaintext using AES-256-GCM. Returns ciphertext + tag."""
    cipher = AESGCM(key)
    ciphertext = cipher.encrypt(nonce, plaintext, None)
    return ciphertext

def decrypt_data(ciphertext: bytes, key: bytes, nonce: bytes) -> bytes:
    """Decrypt ciphertext using AES-256-GCM. Verifies authentication tag."""
    cipher = AESGCM(key)
    plaintext = cipher.decrypt(nonce, ciphertext, None)
    return plaintext
