import struct
from pathlib import Path

def read_plaintext_file(file_path: str) -> bytes:
    """Read plaintext file and return its contents as bytes."""
    return Path(file_path).read_bytes()

def write_encrypted_file(file_path: str, salt: bytes, nonce: bytes, ciphertext: bytes) -> None:
    """Write encrypted artifact: salt (16) + nonce (12) + ciphertext + tag (16)."""
    encrypted_data = salt + nonce + ciphertext
    Path(file_path).write_bytes(encrypted_data)

def read_encrypted_file(file_path: str) -> tuple[bytes, bytes, bytes]:
    """Read encrypted file and extract salt, nonce, and ciphertext+tag."""
    data = Path(file_path).read_bytes()
    if len(data) < 28:
        raise ValueError("Encrypted file too short")
    salt = data[:16]
    nonce = data[16:28]
    ciphertext = data[28:]
    return salt, nonce, ciphertext

def write_decrypted_file(file_path: str, plaintext: bytes) -> None:
    """Write decrypted plaintext to file."""
    Path(file_path).write_bytes(plaintext)
