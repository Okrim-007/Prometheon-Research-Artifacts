import os
import hashlib
import hmac
from typing import Tuple


class EncryptionService:
    def __init__(self, iterations: int = 100000):
        self.iterations = iterations
        self.key_length = 32
        self.block_size = 16

    def derive_key(self, password: str, salt: bytes) -> bytes:
        return hashlib.pbkdf2_hmac(
            'sha256',
            password.encode('utf-8'),
            salt,
            self.iterations,
            dklen=self.key_length
        )

    def _xor_bytes(self, a: bytes, b: bytes) -> bytes:
        return bytes(x ^ y for x, y in zip(a, b))

    def _pad(self, data: bytes) -> bytes:
        padding_length = self.block_size - (len(data) % self.block_size)
        padding = bytes([padding_length] * padding_length)
        return data + padding

    def _unpad(self, data: bytes) -> bytes:
        padding_length = data[-1]
        if padding_length > self.block_size or padding_length == 0:
            raise ValueError('Invalid padding')
        for i in range(padding_length):
            if data[-(i + 1)] != padding_length:
                raise ValueError('Invalid padding')
        return data[:-padding_length]

    def encrypt(self, plaintext: bytes, password: str) -> Tuple[bytes, bytes, bytes]:
        salt = os.urandom(16)
        iv = os.urandom(self.block_size)
        key = self.derive_key(password, salt)

        padded_plaintext = self._pad(plaintext)
        ciphertext = bytearray()
        previous_block = iv

        for i in range(0, len(padded_plaintext), self.block_size):
            block = padded_plaintext[i:i + self.block_size]
            xored = self._xor_bytes(block, previous_block)
            encrypted_block = self._aes_encrypt_block(xored, key)
            ciphertext.extend(encrypted_block)
            previous_block = encrypted_block

        return salt, iv, bytes(ciphertext)

    def decrypt(self, ciphertext: bytes, password: str, salt: bytes, iv: bytes) -> bytes:
        key = self.derive_key(password, salt)
        plaintext = bytearray()
        previous_block = iv

        if len(ciphertext) % self.block_size != 0:
            raise ValueError('Invalid encrypted file format: ciphertext length not multiple of block size')

        for i in range(0, len(ciphertext), self.block_size):
            block = ciphertext[i:i + self.block_size]
            decrypted_block = self._aes_decrypt_block(block, key)
            xored = self._xor_bytes(decrypted_block, previous_block)
            plaintext.extend(xored)
            previous_block = block

        try:
            return self._unpad(bytes(plaintext))
        except ValueError:
            raise ValueError('Incorrect password or corrupted file')

    def _aes_encrypt_block(self, block: bytes, key: bytes) -> bytes:
        from Crypto.Cipher import AES
        cipher = AES.new(key, AES.MODE_ECB)
        return cipher.encrypt(block)

    def _aes_decrypt_block(self, block: bytes, key: bytes) -> bytes:
        from Crypto.Cipher import AES
        cipher = AES.new(key, AES.MODE_ECB)
        return cipher.decrypt(block)
