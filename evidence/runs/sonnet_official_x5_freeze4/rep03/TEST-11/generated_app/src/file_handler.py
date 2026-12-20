from pathlib import Path
import struct
from typing import Tuple
from src.exceptions import FileHandlerError


class FileHandler:
    """File I/O operations for encryption/decryption"""
    
    @staticmethod
    def read_plaintext(file_path: Path) -> bytes:
        """Read plaintext file as bytes"""
        try:
            with open(file_path, 'rb') as f:
                return f.read()
        except Exception as e:
            raise FileHandlerError(f"Failed to read plaintext file: {e}")
    
    @staticmethod
    def read_encrypted(file_path: Path) -> Tuple[bytes, bytes, bytes]:
        """Read encrypted file and parse header, return (salt, iv, ciphertext)"""
        try:
            with open(file_path, 'rb') as f:
                data = f.read()
            
            if len(data) < 48:
                raise FileHandlerError("Encrypted file too short")
            
            salt = data[:32]
            iv = data[32:48]
            ciphertext = data[48:]
            
            return salt, iv, ciphertext
        except FileHandlerError:
            raise
        except Exception as e:
            raise FileHandlerError(f"Failed to read encrypted file: {e}")
    
    @staticmethod
    def write_encrypted(file_path: Path, salt: bytes, iv: bytes, ciphertext: bytes) -> None:
        """Write encrypted file with header"""
        try:
            with open(file_path, 'wb') as f:
                f.write(salt)
                f.write(iv)
                f.write(ciphertext)
        except Exception as e:
            raise FileHandlerError(f"Failed to write encrypted file: {e}")
    
    @staticmethod
    def write_plaintext(file_path: Path, plaintext: bytes) -> None:
        """Write plaintext file"""
        try:
            with open(file_path, 'wb') as f:
                f.write(plaintext)
        except Exception as e:
            raise FileHandlerError(f"Failed to write plaintext file: {e}")
