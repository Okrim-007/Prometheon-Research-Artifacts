import os
import secrets
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.backends import default_backend
from src.exceptions import EncryptionError, DecryptionError


class EncryptionService:
    """Handles AES-256-CBC encryption and decryption with PBKDF2 key derivation"""
    
    SALT_SIZE = 32
    IV_SIZE = 16
    KEY_SIZE = 32
    PBKDF2_ITERATIONS = 600000
    
    def __init__(self):
        self.backend = default_backend()
    
    def _derive_key(self, password: str, salt: bytes) -> bytes:
        """Derive a 256-bit key from password using PBKDF2-HMAC-SHA256"""
        kdf = PBKDF2HMAC(
            algorithm=hashes.SHA256(),
            length=self.KEY_SIZE,
            salt=salt,
            iterations=self.PBKDF2_ITERATIONS,
            backend=self.backend
        )
        return kdf.derive(password.encode('utf-8'))
    
    def encrypt(self, plaintext: bytes, password: str) -> tuple[bytes, bytes, bytes]:
        """Encrypt plaintext using AES-256-CBC
        
        Returns:
            tuple: (salt, iv, ciphertext)
        """
        try:
            salt = secrets.token_bytes(self.SALT_SIZE)
            iv = secrets.token_bytes(self.IV_SIZE)
            key = self._derive_key(password, salt)
            
            cipher = Cipher(
                algorithms.AES(key),
                modes.CBC(iv),
                backend=self.backend
            )
            encryptor = cipher.encryptor()
            
            # PKCS7 padding
            padding_length = 16 - (len(plaintext) % 16)
            padded_plaintext = plaintext + bytes([padding_length] * padding_length)
            
            ciphertext = encryptor.update(padded_plaintext) + encryptor.finalize()
            
            return salt, iv, ciphertext
        except Exception as e:
            raise EncryptionError(f"Encryption failed: {str(e)}")
    
    def decrypt(self, salt: bytes, iv: bytes, ciphertext: bytes, password: str) -> bytes:
        """Decrypt ciphertext using AES-256-CBC
        
        Returns:
            bytes: decrypted plaintext
        """
        try:
            key = self._derive_key(password, salt)
            
            cipher = Cipher(
                algorithms.AES(key),
                modes.CBC(iv),
                backend=self.backend
            )
            decryptor = cipher.decryptor()
            
            padded_plaintext = decryptor.update(ciphertext) + decryptor.finalize()
            
            # Remove PKCS7 padding
            padding_length = padded_plaintext[-1]
            if padding_length > 16 or padding_length == 0:
                raise DecryptionError("Invalid padding")
            
            plaintext = padded_plaintext[:-padding_length]
            
            return plaintext
        except DecryptionError:
            raise
        except Exception as e:
            raise DecryptionError(f"Decryption failed: {str(e)}")
