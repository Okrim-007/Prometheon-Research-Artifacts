from pathlib import Path
from typing import Tuple


class FileHandler:
    def read_plaintext(self, file_path: Path) -> bytes:
        if not file_path.exists():
            raise FileNotFoundError(f'Input file not found: {file_path}')
        
        with open(file_path, 'rb') as f:
            return f.read()

    def write_encrypted(self, file_path: Path, salt: bytes, iv: bytes, ciphertext: bytes) -> None:
        file_path.parent.mkdir(parents=True, exist_ok=True)
        
        with open(file_path, 'wb') as f:
            f.write(salt)
            f.write(iv)
            f.write(ciphertext)

    def read_encrypted(self, file_path: Path) -> Tuple[bytes, bytes, bytes]:
        if not file_path.exists():
            raise FileNotFoundError(f'Input file not found: {file_path}')
        
        with open(file_path, 'rb') as f:
            data = f.read()
        
        if len(data) < 32:
            raise ValueError('Invalid encrypted file format: file too short')
        
        salt = data[0:16]
        iv = data[16:32]
        ciphertext = data[32:]
        
        return salt, iv, ciphertext

    def write_plaintext(self, file_path: Path, plaintext: bytes) -> None:
        file_path.parent.mkdir(parents=True, exist_ok=True)
        
        with open(file_path, 'wb') as f:
            f.write(plaintext)
