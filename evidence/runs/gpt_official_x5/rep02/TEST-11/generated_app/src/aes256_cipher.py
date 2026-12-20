from typing import Optional
from Crypto.Cipher import AES
from Crypto.Util.Padding import pad, unpad
from Crypto.Random import get_random_bytes
from encryption_key import EncryptionKey

class AES256Cipher:
    def __init__(self, key: EncryptionKey, iv: Optional[bytes] = None):
        self.key = key.key_bytes
        self.iv = iv or get_random_bytes(16)  # AES block size

    def encrypt(self, plaintext: bytes) -> bytes:
        cipher = AES.new(self.key, AES.MODE_CBC, self.iv)
        padded = pad(plaintext, AES.block_size)
        ciphertext = cipher.encrypt(padded)
        return self.iv + ciphertext  # prepend IV for use in decryption

    def decrypt(self, ciphertext: bytes) -> bytes:
        iv = ciphertext[:16]
        actual_ciphertext = ciphertext[16:]
        cipher = AES.new(self.key, AES.MODE_CBC, iv)
        padded_plaintext = cipher.decrypt(actual_ciphertext)
        plaintext = unpad(padded_plaintext, AES.block_size)
        return plaintext
