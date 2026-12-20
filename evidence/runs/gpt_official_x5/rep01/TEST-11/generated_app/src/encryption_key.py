import hashlib
from dataclasses import dataclass

@dataclass(frozen=True)
class EncryptionKey:
    key_bytes: bytes  # 32 bytes for AES-256


def generate_key(passphrase: str) -> EncryptionKey:
    # Deterministic key generation from passphrase using SHA-256
    key_hash = hashlib.sha256(passphrase.encode('utf-8')).digest()
    return EncryptionKey(key_bytes=key_hash)
