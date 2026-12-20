import os
from typing import Tuple
from entities import EncryptionKey, CipherConfig
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives import padding
from cryptography.hazmat.backends import default_backend


def generate_key() -> EncryptionKey:
    key = os.urandom(32)  # 256 bits
    return EncryptionKey(key=key)


def generate_iv() -> CipherConfig:
    iv = os.urandom(16)  # 128 bits for AES block size
    return CipherConfig(iv=iv)


def encrypt_bytes(key: EncryptionKey, iv: CipherConfig, plaintext: bytes) -> bytes:
    padder = padding.PKCS7(128).padder()
    padded_data = padder.update(plaintext) + padder.finalize()

    cipher = Cipher(algorithms.AES(key.key), modes.CBC(iv.iv), backend=default_backend())
    encryptor = cipher.encryptor()
    ciphertext = encryptor.update(padded_data) + encryptor.finalize()
    return ciphertext


def decrypt_bytes(key: EncryptionKey, iv: CipherConfig, ciphertext: bytes) -> bytes:
    cipher = Cipher(algorithms.AES(key.key), modes.CBC(iv.iv), backend=default_backend())
    decryptor = cipher.decryptor()
    padded_plaintext = decryptor.update(ciphertext) + decryptor.finalize()

    unpadder = padding.PKCS7(128).unpadder()
    plaintext = unpadder.update(padded_plaintext) + unpadder.finalize()
    return plaintext
