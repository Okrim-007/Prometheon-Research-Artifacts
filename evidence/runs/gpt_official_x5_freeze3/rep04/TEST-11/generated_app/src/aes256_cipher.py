import os
from typing import Tuple
from encryption_key import EncryptionKey

class AES256Cipher:
    BLOCK_SIZE = 16  # AES block size in bytes

    def __init__(self, key: EncryptionKey):
        if key.key_length != 32:
            raise ValueError("Key length must be 32 bytes for AES-256")
        self.key = key.key_bytes

    def _pad(self, data: bytes) -> bytes:
        padding_len = self.BLOCK_SIZE - (len(data) % self.BLOCK_SIZE)
        padding = bytes([padding_len] * padding_len)
        return data + padding

    def _unpad(self, data: bytes) -> bytes:
        if not data or len(data) % self.BLOCK_SIZE != 0:
            raise ValueError("Invalid padded data length")
        padding_len = data[-1]
        if padding_len < 1 or padding_len > self.BLOCK_SIZE:
            raise ValueError("Invalid padding length")
        if data[-padding_len:] != bytes([padding_len] * padding_len):
            raise ValueError("Invalid padding bytes")
        return data[:-padding_len]

    def encrypt(self, plaintext: bytes) -> bytes:
        from Cryptodome.Cipher import AES
        iv = os.urandom(self.BLOCK_SIZE)
        cipher = AES.new(self.key, AES.MODE_CBC, iv)
        padded = self._pad(plaintext)
        ciphertext = cipher.encrypt(padded)
        return iv + ciphertext

    def decrypt(self, ciphertext: bytes) -> bytes:
        from Cryptodome.Cipher import AES
        if len(ciphertext) < self.BLOCK_SIZE or len(ciphertext) % self.BLOCK_SIZE != 0:
            raise ValueError("Invalid ciphertext length")
        iv = ciphertext[:self.BLOCK_SIZE]
        actual_ciphertext = ciphertext[self.BLOCK_SIZE:]
        cipher = AES.new(self.key, AES.MODE_CBC, iv)
        padded_plaintext = cipher.decrypt(actual_ciphertext)
        return self._unpad(padded_plaintext)


def encrypt(key: EncryptionKey, plaintext: bytes) -> bytes:
    cipher = AES256Cipher(key)
    return cipher.encrypt(plaintext)


def decrypt(key: EncryptionKey, ciphertext: bytes) -> bytes:
    cipher = AES256Cipher(key)
    return cipher.decrypt(ciphertext)
