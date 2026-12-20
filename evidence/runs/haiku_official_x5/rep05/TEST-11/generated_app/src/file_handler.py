from pathlib import Path
import struct

def read_file(file_path: str) -> bytes:
    path = Path(file_path)
    if not path.exists():
        raise FileNotFoundError(f"File not found: {file_path}")
    return path.read_bytes()

def write_file(file_path: str, data: bytes) -> None:
    path = Path(file_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(data)

def read_encrypted_file(file_path: str) -> bytes:
    return read_file(file_path)

def write_encrypted_file(file_path: str, encrypted_data: bytes) -> None:
    write_file(file_path, encrypted_data)
