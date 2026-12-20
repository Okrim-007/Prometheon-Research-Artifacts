"""Handles AES-256-CBC encryption and decryption operations with PBKDF2 key derivation."""

import os
import secrets
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.backends import default_backend


class EncryptionService:
    """Service for encrypting and decrypting data using AES-256-CBC."""
    
    SALT_SIZE = 16
    IV_SIZE = 16
    KEY_SIZE = 32
    ITERATIONS = 100000
    
    def __init__(self):
        self.backend = default_backend()
    
    def _derive_key(self, password: str, salt: bytes) -> bytes:
        """Derive a 32-byte AES-256 key from password and salt using PBKDF2-HMAC-SHA256."""
        kdf = PBKDF2HMAC(
            algorithm=hashes.SHA256(),
            length=self.KEY_SIZE,
            salt=salt,
            iterations=self.ITERATIONS,
            backend=self.backend
        )
        return kdf.derive(password.encode('utf-8'))
    
    def encrypt(self, plaintext: bytes, password: str) -> bytes:
        """Encrypt plaintext using AES-256-CBC.
        
        Returns: [16-byte salt][16-byte IV][encrypted data]
        """
        salt = secrets.token_bytes(self.SALT_SIZE)
        iv = secrets.token_bytes(self.IV_SIZE)
        key = self._derive_key(password, salt)
        
        cipher = Cipher(
            algorithms.AES(key),
            modes.CBC(iv),
            backend=self.backend
        )
        encryptor = cipher.encryptor()
        
        # Apply PKCS7 padding
        padding_length = 16 - (len(plaintext) % 16)
        padded_plaintext = plaintext + bytes([padding_length] * padding_length)
        
        ciphertext = encryptor.update(padded_plaintext) + encryptor.finalize()
        
        return salt + iv + ciphertext
    
    def decrypt(self, encrypted_data: bytes, password: str) -> bytes:
        """Decrypt data encrypted with AES-256-CBC.
        
        Expected format: [16-byte salt][16-byte IV][encrypted data]
        """
        if len(encrypted_data) < self.SALT_SIZE + self.IV_SIZE:
            raise ValueError("Invalid encrypted data: too short")
        
        salt = encrypted_data[:self.SALT_SIZE]
        iv = encrypted_data[self.SALT_SIZE:self.SALT_SIZE + self.IV_SIZE]
        ciphertext = encrypted_data[self.SALT_SIZE + self.IV_SIZE:]
        
        key = self._derive_key(password, salt)
        
        cipher = Cipher(
            algorithms.AES(key),
            modes.CBC(iv),
            backend=self.backend
        )
        decryptor = cipher.decryptor()
        
        try:
            padded_plaintext = decryptor.update(ciphertext) + decryptor.finalize()
        except Exception as e:
            raise ValueError(f"Decryption failed: {e}")
        
        # Remove PKCS7 padding
        if len(padded_plaintext) == 0:
            raise ValueError("Decryption failed: empty result")
        
        padding_length = padded_plaintext[-1]
        if padding_length > 16 or padding_length == 0:
            raise ValueError("Decryption failed: invalid padding")
        
        for i in range(padding_length):
            if padded_plaintext[-(i+1)] != padding_length:
                raise ValueError("Decryption failed: invalid padding")
        
        return padded_plaintext[:-padding_length]
