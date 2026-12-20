import os
import hashlib
from dataclasses import dataclass
from typing import ClassVar
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.backends import default_backend

@dataclass(frozen=True)
class EncryptionKey:
    key_bytes: bytes

    KEY_SIZE: ClassVar[int] = 32  # 256 bits

    @classmethod
    def from_password(cls, password: str, salt: bytes) -> 'EncryptionKey':
        # Derive a 256-bit key from password and salt using PBKDF2-HMAC-SHA256
        key = hashlib.pbkdf2_hmac('sha256', password.encode('utf-8'), salt, 100_000, cls.KEY_SIZE)
        return cls(key)

    @classmethod
    def generate_random(cls) -> 'EncryptionKey':
        return cls(os.urandom(cls.KEY_SIZE))

class AES256Cipher:
    BLOCK_SIZE = 16  # AES block size in bytes

    def __init__(self, key: EncryptionKey, iv: bytes):
        if len(iv) != self.BLOCK_SIZE:
            raise ValueError(f"IV must be {self.BLOCK_SIZE} bytes long")
        self.key = key.key_bytes
        self.iv = iv
        self.backend = default_backend()

    def encrypt(self, plaintext: bytes) -> bytes:
        # PKCS7 padding
        pad_len = self.BLOCK_SIZE - (len(plaintext) % self.BLOCK_SIZE)
        padding = bytes([pad_len] * pad_len)
        padded = plaintext + padding

        cipher = Cipher(algorithms.AES(self.key), modes.CBC(self.iv), backend=self.backend)
        encryptor = cipher.encryptor()
        ciphertext = encryptor.update(padded) + encryptor.finalize()
        return ciphertext

    def decrypt(self, ciphertext: bytes) -> bytes:
        cipher = Cipher(algorithms.AES(self.key), modes.CBC(self.iv), backend=self.backend)
        decryptor = cipher.decryptor()
        padded = decryptor.update(ciphertext) + decryptor.finalize()

        # Remove PKCS7 padding
        pad_len = padded[-1]
        if pad_len < 1 or pad_len > self.BLOCK_SIZE:
            raise ValueError("Invalid padding encountered during decryption")
        if padded[-pad_len:] != bytes([pad_len] * pad_len):
            raise ValueError("Invalid padding bytes")
        return padded[:-pad_len]


def encrypt_content(key: EncryptionKey, plaintext: bytes) -> bytes:
    iv = os.urandom(AES256Cipher.BLOCK_SIZE)
    cipher = AES256Cipher(key, iv)
    ciphertext = cipher.encrypt(plaintext)
    # Prepend IV to ciphertext for storage
    return iv + ciphertext


def decrypt_content(key: EncryptionKey, encrypted: bytes) -> bytes:
    if len(encrypted) < AES256Cipher.BLOCK_SIZE:
        raise ValueError("Encrypted content too short to contain IV")
    iv = encrypted[:AES256Cipher.BLOCK_SIZE]
    ciphertext = encrypted[AES256Cipher.BLOCK_SIZE:]
    cipher = AES256Cipher(key, iv)
    plaintext = cipher.decrypt(ciphertext)
    return plaintext
