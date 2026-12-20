import os
from dataclasses import dataclass

@dataclass
class EncryptionKey:
    key_bytes: bytes
    length: int = 32  # AES-256 key length in bytes


def generate_key() -> EncryptionKey:
    key = os.urandom(32)
    return EncryptionKey(key_bytes=key)


def save_key(path: str, key: EncryptionKey) -> None:
    with open(path, 'wb') as f:
        f.write(key.key_bytes)


def load_key(path: str) -> EncryptionKey:
    with open(path, 'rb') as f:
        key_bytes = f.read()
    if len(key_bytes) != 32:
        raise ValueError('Invalid key length, expected 32 bytes for AES-256')
    return EncryptionKey(key_bytes=key_bytes)
