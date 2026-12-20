import os
from typing import Optional
from encryption_key import EncryptionKey

from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.backends import default_backend

class AES256Cipher:
    def __init__(self, key: EncryptionKey):
        if len(key) != 32:
            raise ValueError('Key must be 32 bytes for AES-256')
        self.key = key

    def encrypt(self, plaintext: bytes) -> bytes:
        iv = os.urandom(16)  # AES block size
        cipher = Cipher(algorithms.AES(self.key), modes.CBC(iv), backend=default_backend())
        encryptor = cipher.encryptor()
        padded = self._pkcs7_pad(plaintext)
        ciphertext = encryptor.update(padded) + encryptor.finalize()
        return iv + ciphertext

    def decrypt(self, data: bytes) -> bytes:
        if len(data) < 16:
            raise ValueError('Ciphertext too short')
        iv = data[:16]
        ciphertext = data[16:]
        cipher = Cipher(algorithms.AES(self.key), modes.CBC(iv), backend=default_backend())
        decryptor = cipher.decryptor()
        padded = decryptor.update(ciphertext) + decryptor.finalize()
        return self._pkcs7_unpad(padded)

    @staticmethod
    def _pkcs7_pad(data: bytes, block_size: int = 16) -> bytes:
        pad_len = block_size - (len(data) % block_size)
        return data + bytes([pad_len] * pad_len)

    @staticmethod
    def _pkcs7_unpad(data: bytes) -> bytes:
        if not data:
            raise ValueError('Invalid padding')
        pad_len = data[-1]
        if pad_len < 1 or pad_len > 16:
            raise ValueError('Invalid padding length')
        if data[-pad_len:] != bytes([pad_len] * pad_len):
            raise ValueError('Invalid padding bytes')
        return data[:-pad_len]
