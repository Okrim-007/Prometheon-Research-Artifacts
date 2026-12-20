from pathlib import Path


def read_file(file_path: str) -> bytes:
    """Read plaintext file and return bytes."""
    path = Path(file_path)
    if not path.exists():
        raise FileNotFoundError(f"File not found: {file_path}")
    return path.read_bytes()


def write_file(file_path: str, data: bytes) -> None:
    """Write bytes to file."""
    path = Path(file_path)
    path.write_bytes(data)


def read_encrypted_file(file_path: str) -> tuple[bytes, bytes, bytes]:
    """Read encrypted file and extract salt, IV, and ciphertext.
    
    Format: [16-byte salt][16-byte IV][ciphertext]
    Returns: (salt, iv, ciphertext)
    """
    path = Path(file_path)
    if not path.exists():
        raise FileNotFoundError(f"File not found: {file_path}")
    
    data = path.read_bytes()
    
    if len(data) < 32:
        raise ValueError("File is too small to be a valid encrypted file")
    
    salt = data[:16]
    iv = data[16:32]
    ciphertext = data[32:]
    
    return salt, iv, ciphertext


def write_encrypted_file(file_path: str, salt: bytes, iv: bytes, ciphertext: bytes) -> None:
    """Write encrypted file with format: [salt][IV][ciphertext]."""
    path = Path(file_path)
    data = salt + iv + ciphertext
    path.write_bytes(data)
