from encryption_key import EncryptionKey
from typing import Optional
import os
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.backends import default_backend

class AES256Cipher:
    def __init__(self, key: EncryptionKey, iv: Optional[bytes] = None):
        self.key = key.key_bytes
        self.iv = iv or os.urandom(16)  # AES block size 16 bytes
        self.backend = default_backend()

    def encrypt(self, plaintext: bytes) -> bytes:
        cipher = Cipher(algorithms.AES(self.key), modes.CBC(self.iv), backend=self.backend)
        encryptor = cipher.encryptor()
        padded = self._pkcs7_pad(plaintext)
        ciphertext = encryptor.update(padded) + encryptor.finalize()
        return self.iv + ciphertext  # prepend IV for use in decryption

    def decrypt(self, ciphertext: bytes) -> bytes:
        iv = ciphertext[:16]
        actual_ciphertext = ciphertext[16:]
        cipher = Cipher(algorithms.AES(self.key), modes.CBC(iv), backend=self.backend)
        decryptor = cipher.decryptor()
        padded_plaintext = decryptor.update(actual_ciphertext) + decryptor.finalize()
        return self._pkcs7_unpad(padded_plaintext)

    @staticmethod
    def _pkcs7_pad(data: bytes) -> bytes:
        pad_len = 16 - (len(data) % 16)
        return data + bytes([pad_len] * pad_len)

    @staticmethod
    def _pkcs7_unpad(data: bytes) -> bytes:
        pad_len = data[-1]
        if pad_len < 1 or pad_len > 16:
            raise ValueError('Invalid padding')
        if data[-pad_len:] != bytes([pad_len] * pad_len):
            raise ValueError('Invalid padding')
        return data[:-pad_len]
