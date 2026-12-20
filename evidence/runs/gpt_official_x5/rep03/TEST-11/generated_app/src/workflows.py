from pathlib import Path
from typing import Optional
from file_io import read_file, write_file, FileData
from crypto import EncryptionKey, encrypt_data, decrypt_data

import hashlib


def _derive_iv_from_path(path: Path) -> bytes:
    # Deterministic IV derived from file path using SHA256 truncated to 16 bytes
    h = hashlib.sha256(str(path).encode('utf-8')).digest()
    return h[:16]


def encrypt_file(path: str, key: EncryptionKey) -> None:
    file_data = read_file(path)
    iv = _derive_iv_from_path(file_data.path)
    encrypted_content = encrypt_data(key, iv, file_data.content)
    encrypted_file = FileData(path=file_data.path.with_suffix(file_data.path.suffix + '.enc'), content=encrypted_content)
    write_file(encrypted_file)


def decrypt_file(path: str, key: EncryptionKey) -> None:
    file_data = read_file(path)
    # Remove .enc suffix to get original file path
    if not file_data.path.suffix == '.enc':
        raise ValueError("File does not have .enc suffix")
    original_path = file_data.path.with_suffix('')
    iv = _derive_iv_from_path(original_path)
    decrypted_content = decrypt_data(key, iv, file_data.content)
    decrypted_file = FileData(path=original_path, content=decrypted_content)
    write_file(decrypted_file)
