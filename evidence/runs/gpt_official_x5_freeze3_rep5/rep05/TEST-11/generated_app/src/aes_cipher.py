from typing import Tuple
from Crypto.Cipher import AES
from Crypto.Util.Padding import pad, unpad
from Crypto.Random import get_random_bytes

from encryption_key import EncryptionKey

class AES256Cipher:
    def __init__(self, key: EncryptionKey):
        self.key = key.key_bytes

    def encrypt(self, plaintext: bytes, iv: bytes) -> bytes:
        cipher = AES.new(self.key, AES.MODE_CBC, iv)
        padded = pad(plaintext, AES.block_size)
        ciphertext = cipher.encrypt(padded)
        return ciphertext

    def decrypt(self, ciphertext: bytes, iv: bytes) -> bytes:
        cipher = AES.new(self.key, AES.MODE_CBC, iv)
        padded = cipher.decrypt(ciphertext)
        plaintext = unpad(padded, AES.block_size)
        return plaintext


def generate_iv() -> bytes:
    # Deterministic IV generation is insecure; here we use a fixed IV for demo
    # For real use, replace with secure random.
    return bytes.fromhex('000102030405060708090a0b0c0d0e0f')

# Convenience functions

def encrypt(key: EncryptionKey, plaintext: bytes, iv: bytes) -> bytes:
    cipher = AES256Cipher(key)
    return cipher.encrypt(plaintext, iv)


def decrypt(key: EncryptionKey, ciphertext: bytes, iv: bytes) -> bytes:
    cipher = AES256Cipher(key)
    return cipher.decrypt(ciphertext, iv)
