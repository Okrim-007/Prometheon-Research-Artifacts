from dataclasses import dataclass

@dataclass
class FileData:
    path: str
    data: bytes

@dataclass
class EncryptionKey:
    key: bytes  # 32 bytes for AES-256

@dataclass
class CipherConfig:
    iv: bytes  # 16 bytes for AES CBC mode
