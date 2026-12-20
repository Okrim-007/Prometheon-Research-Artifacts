from dataclasses import dataclass

@dataclass(frozen=True)
class CipherConfig:
    algorithm: str  # e.g., 'AES'
    mode: str       # e.g., 'CBC'
    iv: bytes       # Initialization vector
