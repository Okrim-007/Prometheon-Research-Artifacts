"""Cryptographic operations using AES-256-CBC with PBKDF2 key derivation."""
import os
import secrets
from typing import Tuple


def derive_key(password: str, salt: bytes, iterations: int = 600000) -> bytes:
    """Derive a 32-byte key from password using PBKDF2-HMAC-SHA256.
    
    Args:
        password: User password string
        salt: 32-byte salt for key derivation
        iterations: Number of PBKDF2 iterations (default 600000)
    
    Returns:
        32-byte derived key
    """
    import hashlib
    return hashlib.pbkdf2_hmac('sha256', password.encode('utf-8'), salt, iterations, dklen=32)


def encrypt_data(plaintext: bytes, password: str) -> bytes:
    """Encrypt data using AES-256-CBC.
    
    Args:
        plaintext: Data to encrypt
        password: Encryption password
    
    Returns:
        Encrypted data with prepended salt (32 bytes) and IV (16 bytes)
    """
    try:
        from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
        from cryptography.hazmat.backends import default_backend
    except ImportError:
        # Fallback implementation using standard library only
        import hashlib
        from Crypto.Cipher import AES
        from Crypto.Util.Padding import pad
        
        salt = secrets.token_bytes(32)
        key = derive_key(password, salt)
        iv = secrets.token_bytes(16)
        
        cipher = AES.new(key, AES.MODE_CBC, iv)
        padded_data = pad(plaintext, AES.block_size)
        ciphertext = cipher.encrypt(padded_data)
        
        return salt + iv + ciphertext
    
    salt = secrets.token_bytes(32)
    key = derive_key(password, salt)
    iv = secrets.token_bytes(16)
    
    cipher = Cipher(algorithms.AES(key), modes.CBC(iv), backend=default_backend())
    encryptor = cipher.encryptor()
    
    # Manual PKCS7 padding
    block_size = 16
    padding_length = block_size - (len(plaintext) % block_size)
    padded_data = plaintext + bytes([padding_length] * padding_length)
    
    ciphertext = encryptor.update(padded_data) + encryptor.finalize()
    
    return salt + iv + ciphertext


def decrypt_data(ciphertext: bytes, password: str) -> bytes:
    """Decrypt data using AES-256-CBC.
    
    Args:
        ciphertext: Encrypted data with prepended salt and IV
        password: Decryption password
    
    Returns:
        Decrypted plaintext data
    
    Raises:
        ValueError: If ciphertext is too short or padding is invalid
    """
    if len(ciphertext) < 48:
        raise ValueError("Ciphertext too short")
    
    salt = ciphertext[:32]
    iv = ciphertext[32:48]
    encrypted_data = ciphertext[48:]
    
    key = derive_key(password, salt)
    
    try:
        from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
        from cryptography.hazmat.backends import default_backend
    except ImportError:
        # Fallback implementation
        from Crypto.Cipher import AES
        from Crypto.Util.Padding import unpad
        
        cipher = AES.new(key, AES.MODE_CBC, iv)
        padded_plaintext = cipher.decrypt(encrypted_data)
        plaintext = unpad(padded_plaintext, AES.block_size)
        
        return plaintext
    
    cipher = Cipher(algorithms.AES(key), modes.CBC(iv), backend=default_backend())
    decryptor = cipher.decryptor()
    
    padded_plaintext = decryptor.update(encrypted_data) + decryptor.finalize()
    
    # Manual PKCS7 unpadding
    padding_length = padded_plaintext[-1]
    if padding_length < 1 or padding_length > 16:
        raise ValueError("Invalid padding")
    
    for i in range(padding_length):
        if padded_plaintext[-(i+1)] != padding_length:
            raise ValueError("Invalid padding")
    
    plaintext = padded_plaintext[:-padding_length]
    
    return plaintext
