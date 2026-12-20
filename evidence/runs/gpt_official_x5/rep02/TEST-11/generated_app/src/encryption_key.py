import os
from dataclasses import dataclass

@dataclass
class EncryptionKey:
    key_bytes: bytes
    key_length: int = 32  # AES-256 key length in bytes


def generate_key() -> EncryptionKey:
    key = os.urandom(32)  # 256 bits
    return EncryptionKey(key_bytes=key)


def load_key(path: str) -> EncryptionKey:
    with open(path, 'rb') as f:
        key = f.read()
    if len(key) != 32:
        raise ValueError(f"Invalid key length: expected 32 bytes, got {len(key)}")
    return EncryptionKey(key_bytes=key)
