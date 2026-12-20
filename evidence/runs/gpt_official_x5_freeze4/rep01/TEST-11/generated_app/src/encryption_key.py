import os

class EncryptionKey:
    """Represents an AES-256 encryption key."""

    KEY_LENGTH = 32  # 256 bits

    def __init__(self, key_bytes: bytes):
        if not isinstance(key_bytes, bytes):
            raise TypeError("Key must be bytes.")
        if len(key_bytes) != self.KEY_LENGTH:
            raise ValueError(f"Key must be {self.KEY_LENGTH} bytes long.")
        self._key = key_bytes

    @property
    def bytes(self) -> bytes:
        return self._key


def generate_key() -> EncryptionKey:
    """Generate a new random AES-256 key."""
    key_bytes = os.urandom(EncryptionKey.KEY_LENGTH)
    return EncryptionKey(key_bytes)
