"""Cryptographic service for AES-256-CBC encryption and decryption."""

from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.backends import default_backend
from cryptography.hazmat.primitives import padding
import os
import hashlib


class EncryptionService:
    """Provides AES-256-CBC encryption and decryption with PBKDF2 key derivation."""
    
    SALT_SIZE = 32
    IV_SIZE = 16
    KEY_SIZE = 32
    ITERATIONS = 600000
    
    def __init__(self, password: str):
        """Initialize encryption service with a password.
        
        Args:
            password: The password to use for key derivation
        """
        self.password = password.encode('utf-8')
    
    def _derive_key(self, salt: bytes) -> bytes:
        """Derive encryption key from password using PBKDF2.
        
        Args:
            salt: Salt bytes for key derivation
            
        Returns:
            32-byte encryption key
        """
        kdf = PBKDF2HMAC(
            algorithm=hashes.SHA256(),
            length=self.KEY_SIZE,
            salt=salt,
            iterations=self.ITERATIONS,
            backend=default_backend()
        )
        return kdf.derive(self.password)
    
    def encrypt(self, plaintext: bytes) -> bytes:
        """Encrypt plaintext using AES-256-CBC.
        
        Args:
            plaintext: Data to encrypt
            
        Returns:
            Encrypted data with format: [32-byte salt][16-byte IV][encrypted data]
        """
        # Generate random salt and IV
        salt = os.urandom(self.SALT_SIZE)
        iv = os.urandom(self.IV_SIZE)
        
        # Derive key from password and salt
        key = self._derive_key(salt)
        
        # Apply PKCS7 padding
        padder = padding.PKCS7(128).padder()
        padded_data = padder.update(plaintext) + padder.finalize()
        
        # Encrypt with AES-256-CBC
        cipher = Cipher(
            algorithms.AES(key),
            modes.CBC(iv),
            backend=default_backend()
        )
        encryptor = cipher.encryptor()
        ciphertext = encryptor.update(padded_data) + encryptor.finalize()
        
        # Return salt + IV + ciphertext
        return salt + iv + ciphertext
    
    def decrypt(self, encrypted_data: bytes) -> bytes:
        """Decrypt data encrypted with AES-256-CBC.
        
        Args:
            encrypted_data: Data with format [32-byte salt][16-byte IV][encrypted data]
            
        Returns:
            Decrypted plaintext
            
        Raises:
            ValueError: If encrypted data is too short or decryption fails
        """
        if len(encrypted_data) < self.SALT_SIZE + self.IV_SIZE:
            raise ValueError("Encrypted data is too short")
        
        # Extract salt, IV, and ciphertext
        salt = encrypted_data[:self.SALT_SIZE]
        iv = encrypted_data[self.SALT_SIZE:self.SALT_SIZE + self.IV_SIZE]
        ciphertext = encrypted_data[self.SALT_SIZE + self.IV_SIZE:]
        
        # Derive key from password and salt
        key = self._derive_key(salt)
        
        # Decrypt with AES-256-CBC
        cipher = Cipher(
            algorithms.AES(key),
            modes.CBC(iv),
            backend=default_backend()
        )
        decryptor = cipher.decryptor()
        padded_plaintext = decryptor.update(ciphertext) + decryptor.finalize()
        
        # Remove PKCS7 padding
        unpadder = padding.PKCS7(128).unpadder()
        plaintext = unpadder.update(padded_plaintext) + unpadder.finalize()
        
        return plaintext
