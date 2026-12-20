import os
from dataclasses import dataclass

@dataclass(frozen=True)
class EncryptionKey:
    key_bytes: bytes
    key_length: int


def generate_key() -> EncryptionKey:
    key_length = 32  # 256 bits
    key_bytes = os.urandom(key_length)
    return EncryptionKey(key_bytes=key_bytes, key_length=key_length)


def load_key(path: str) -> EncryptionKey:
    with open(path, 'rb') as f:
        key_bytes = f.read()
    if len(key_bytes) != 32:
        raise ValueError(f"Invalid key length: expected 32 bytes, got {len(key_bytes)}")
    return EncryptionKey(key_bytes=key_bytes, key_length=32)
