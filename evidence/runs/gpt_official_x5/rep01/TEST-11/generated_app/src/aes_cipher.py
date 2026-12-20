from typing import Optional
from Crypto.Cipher import AES
from Crypto.Util.Padding import pad, unpad

class AES256Cipher:
    def __init__(self, key: bytes, iv: Optional[bytes] = None):
        if len(key) != 32:
            raise ValueError('Key must be 32 bytes for AES-256')
        self.key = key
        if iv is not None and len(iv) != 16:
            raise ValueError('IV must be 16 bytes for AES CBC mode')
        self.iv = iv

    def encrypt(self, plaintext: bytes) -> bytes:
        # Use provided IV or default to 16 zero bytes (deterministic)
        iv = self.iv if self.iv is not None else b'\x00' * 16
        cipher = AES.new(self.key, AES.MODE_CBC, iv)
        padded = pad(plaintext, AES.block_size)
        ciphertext = cipher.encrypt(padded)
        return ciphertext

    def decrypt(self, ciphertext: bytes) -> bytes:
        iv = self.iv if self.iv is not None else b'\x00' * 16
        cipher = AES.new(self.key, AES.MODE_CBC, iv)
        padded = cipher.decrypt(ciphertext)
        plaintext = unpad(padded, AES.block_size)
        return plaintext
