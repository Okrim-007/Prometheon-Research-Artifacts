import os
from typing import NewType

EncryptionKey = NewType('EncryptionKey', bytes)

KEY_SIZE = 32  # 256 bits


def generate_key() -> EncryptionKey:
    return EncryptionKey(os.urandom(KEY_SIZE))


def save_key(path: str, key: EncryptionKey) -> None:
    with open(path, 'wb') as f:
        f.write(key)


def load_key(path: str) -> EncryptionKey:
    with open(path, 'rb') as f:
        key = f.read()
    if len(key) != KEY_SIZE:
        raise ValueError(f'Invalid key size: expected {KEY_SIZE} bytes, got {len(key)} bytes')
    return EncryptionKey(key)
