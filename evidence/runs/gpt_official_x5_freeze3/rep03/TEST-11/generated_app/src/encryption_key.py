import os

class EncryptionKey:
    def __init__(self, key_bytes: bytes):
        if len(key_bytes) != 32:
            raise ValueError('Key must be 32 bytes for AES-256')
        self.key = key_bytes


def generate_key() -> EncryptionKey:
    key_bytes = os.urandom(32)
    return EncryptionKey(key_bytes)


def load_key(path: str) -> EncryptionKey:
    with open(path, 'rb') as f:
        key_bytes = f.read()
    if len(key_bytes) != 32:
        raise ValueError('Key file does not contain 32 bytes')
    return EncryptionKey(key_bytes)


def save_key(path: str, key: EncryptionKey) -> None:
    with open(path, 'wb') as f:
        f.write(key.key)
