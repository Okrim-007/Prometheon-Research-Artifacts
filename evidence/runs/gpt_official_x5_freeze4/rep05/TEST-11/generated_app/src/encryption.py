import os
import hashlib
from typing import NamedTuple
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.backends import default_backend

class EncryptionKey(NamedTuple):
    key: bytes  # 32 bytes for AES-256

class AES256Cipher:
    def __init__(self, key: EncryptionKey):
        if len(key.key) != 32:
            raise ValueError("Key must be 32 bytes for AES-256")
        self.key = key.key
        self.backend = default_backend()

    def encrypt(self, plaintext: bytes) -> bytes:
        iv = os.urandom(16)  # AES block size
        cipher = Cipher(algorithms.AES(self.key), modes.CBC(iv), backend=self.backend)
        encryptor = cipher.encryptor()
        padded = self._pkcs7_pad(plaintext)
        ciphertext = encryptor.update(padded) + encryptor.finalize()
        return iv + ciphertext

    def decrypt(self, ciphertext: bytes) -> bytes:
        if len(ciphertext) < 16:
            raise ValueError("Ciphertext too short")
        iv = ciphertext[:16]
        actual_ciphertext = ciphertext[16:]
        cipher = Cipher(algorithms.AES(self.key), modes.CBC(iv), backend=self.backend)
        decryptor = cipher.decryptor()
        padded_plaintext = decryptor.update(actual_ciphertext) + decryptor.finalize()
        plaintext = self._pkcs7_unpad(padded_plaintext)
        return plaintext

    @staticmethod
    def _pkcs7_pad(data: bytes) -> bytes:
        block_size = 16
        padding_len = block_size - (len(data) % block_size)
        padding = bytes([padding_len] * padding_len)
        return data + padding

    @staticmethod
    def _pkcs7_unpad(data: bytes) -> bytes:
        if not data:
            raise ValueError("Invalid padding")
        padding_len = data[-1]
        if padding_len < 1 or padding_len > 16:
            raise ValueError("Invalid padding length")
        if data[-padding_len:] != bytes([padding_len] * padding_len):
            raise ValueError("Invalid padding bytes")
        return data[:-padding_len]

def encrypt_content(key: EncryptionKey, plaintext: bytes) -> bytes:
    cipher = AES256Cipher(key)
    return cipher.encrypt(plaintext)

def decrypt_content(key: EncryptionKey, ciphertext: bytes) -> bytes:
    cipher = AES256Cipher(key)
    return cipher.decrypt(ciphertext)
