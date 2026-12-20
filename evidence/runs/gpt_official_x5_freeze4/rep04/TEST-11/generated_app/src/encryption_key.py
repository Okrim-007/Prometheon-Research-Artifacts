import os
from dataclasses import dataclass

@dataclass(frozen=True)
class EncryptionKey:
    key_bytes: bytes

    def __post_init__(self):
        if len(self.key_bytes) != 32:
            raise ValueError('EncryptionKey must be 32 bytes for AES-256')


def generate_key() -> EncryptionKey:
    key = os.urandom(32)  # 256 bits
    return EncryptionKey(key_bytes=key)
