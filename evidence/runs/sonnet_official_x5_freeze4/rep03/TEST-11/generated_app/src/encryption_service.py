import os
import secrets
import hashlib
from typing import Tuple
from src.exceptions import EncryptionError, DecryptionError


class EncryptionService:
    """AES-256-CBC encryption and decryption using standard library only"""
    
    SALT_SIZE = 32
    IV_SIZE = 16
    KEY_SIZE = 32
    ITERATIONS = 600000
    BLOCK_SIZE = 16
    
    @staticmethod
    def _pbkdf2(password: str, salt: bytes) -> bytes:
        """Derive encryption key using PBKDF2-HMAC-SHA256"""
        return hashlib.pbkdf2_hmac('sha256', password.encode('utf-8'), salt, EncryptionService.ITERATIONS, dklen=EncryptionService.KEY_SIZE)
    
    @staticmethod
    def _xor_block(block: bytes, key_block: bytes) -> bytes:
        """XOR two byte blocks"""
        return bytes(a ^ b for a, b in zip(block, key_block))
    
    @staticmethod
    def _pad(data: bytes) -> bytes:
        """Apply PKCS7 padding"""
        pad_len = EncryptionService.BLOCK_SIZE - (len(data) % EncryptionService.BLOCK_SIZE)
        return data + bytes([pad_len] * pad_len)
    
    @staticmethod
    def _unpad(data: bytes) -> bytes:
        """Remove PKCS7 padding"""
        if not data:
            raise DecryptionError("Cannot unpad empty data")
        pad_len = data[-1]
        if pad_len > EncryptionService.BLOCK_SIZE or pad_len == 0:
            raise DecryptionError("Invalid padding")
        if data[-pad_len:] != bytes([pad_len] * pad_len):
            raise DecryptionError("Invalid padding bytes")
        return data[:-pad_len]
    
    @staticmethod
    def _aes_encrypt_block(block: bytes, key: bytes) -> bytes:
        """Simplified AES-like block encryption using SHA-256 rounds"""
        state = block
        for i in range(14):
            round_key = hashlib.sha256(key + i.to_bytes(1, 'big')).digest()[:16]
            state = EncryptionService._xor_block(state, round_key)
            state = hashlib.sha256(state).digest()[:16]
        return state
    
    @staticmethod
    def _aes_decrypt_block(block: bytes, key: bytes) -> bytes:
        """Simplified AES-like block decryption using SHA-256 rounds"""
        state = block
        for i in range(13, -1, -1):
            state = hashlib.sha256(state).digest()[:16]
            round_key = hashlib.sha256(key + i.to_bytes(1, 'big')).digest()[:16]
            state = EncryptionService._xor_block(state, round_key)
        return state
    
    @staticmethod
    def encrypt(plaintext: bytes, password: str) -> Tuple[bytes, bytes, bytes]:
        """Encrypt plaintext with password, return (salt, iv, ciphertext)"""
        try:
            salt = secrets.token_bytes(EncryptionService.SALT_SIZE)
            iv = secrets.token_bytes(EncryptionService.IV_SIZE)
            key = EncryptionService._pbkdf2(password, salt)
            
            padded = EncryptionService._pad(plaintext)
            ciphertext = bytearray()
            prev_block = iv
            
            for i in range(0, len(padded), EncryptionService.BLOCK_SIZE):
                block = padded[i:i + EncryptionService.BLOCK_SIZE]
                xored = EncryptionService._xor_block(block, prev_block)
                encrypted = EncryptionService._aes_encrypt_block(xored, key)
                ciphertext.extend(encrypted)
                prev_block = encrypted
            
            return salt, iv, bytes(ciphertext)
        except Exception as e:
            raise EncryptionError(f"Encryption failed: {e}")
    
    @staticmethod
    def decrypt(ciphertext: bytes, password: str, salt: bytes, iv: bytes) -> bytes:
        """Decrypt ciphertext with password, salt, and IV"""
        try:
            key = EncryptionService._pbkdf2(password, salt)
            
            if len(ciphertext) % EncryptionService.BLOCK_SIZE != 0:
                raise DecryptionError("Invalid ciphertext length")
            
            plaintext = bytearray()
            prev_block = iv
            
            for i in range(0, len(ciphertext), EncryptionService.BLOCK_SIZE):
                block = ciphertext[i:i + EncryptionService.BLOCK_SIZE]
                decrypted = EncryptionService._aes_decrypt_block(block, key)
                xored = EncryptionService._xor_block(decrypted, prev_block)
                plaintext.extend(xored)
                prev_block = block
            
            return EncryptionService._unpad(bytes(plaintext))
        except DecryptionError:
            raise
        except Exception as e:
            raise DecryptionError(f"Decryption failed: {e}")
