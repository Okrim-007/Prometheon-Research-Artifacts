from pathlib import Path
from typing import Tuple


class FileHandler:
    @staticmethod
    def read_plaintext(file_path: Path) -> bytes:
        if not file_path.exists():
            raise FileNotFoundError(f'Input file not found: {file_path}')
        with open(file_path, 'rb') as f:
            return f.read()

    @staticmethod
    def write_encrypted(file_path: Path, salt: bytes, iv: bytes, ciphertext: bytes) -> None:
        with open(file_path, 'wb') as f:
            f.write(salt)
            f.write(iv)
            f.write(ciphertext)

    @staticmethod
    def read_encrypted(file_path: Path) -> Tuple[bytes, bytes, bytes]:
        if not file_path.exists():
            raise FileNotFoundError(f'Input file not found: {file_path}')
        
        with open(file_path, 'rb') as f:
            data = f.read()
        
        if len(data) < 32:
            raise ValueError('Invalid encrypted file format: file too short')
        
        salt = data[:16]
        iv = data[16:32]
        ciphertext = data[32:]
        
        return salt, iv, ciphertext

    @staticmethod
    def write_plaintext(file_path: Path, plaintext: bytes) -> None:
        with open(file_path, 'wb') as f:
            f.write(plaintext)
