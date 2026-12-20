from pathlib import Path
import struct
from src.exceptions import FileHandlerError


class FileHandler:
    """Handles file I/O operations for encryption and decryption"""
    
    SALT_SIZE = 32
    IV_SIZE = 16
    
    def read_plaintext(self, file_path: str) -> bytes:
        """Read plaintext file in binary mode
        
        Args:
            file_path: Path to the plaintext file
            
        Returns:
            bytes: File contents
        """
        try:
            path = Path(file_path)
            if not path.exists():
                raise FileHandlerError(f"File not found: {file_path}")
            
            with open(path, 'rb') as f:
                return f.read()
        except FileHandlerError:
            raise
        except PermissionError:
            raise FileHandlerError(f"Permission denied: {file_path}")
        except Exception as e:
            raise FileHandlerError(f"Failed to read file: {str(e)}")
    
    def write_encrypted(self, file_path: str, salt: bytes, iv: bytes, ciphertext: bytes) -> None:
        """Write encrypted data to file with format: [salt][iv][ciphertext]
        
        Args:
            file_path: Path to output file
            salt: 32-byte salt
            iv: 16-byte initialization vector
            ciphertext: Encrypted data
        """
        try:
            path = Path(file_path)
            path.parent.mkdir(parents=True, exist_ok=True)
            
            with open(path, 'wb') as f:
                f.write(salt)
                f.write(iv)
                f.write(ciphertext)
        except PermissionError:
            raise FileHandlerError(f"Permission denied: {file_path}")
        except Exception as e:
            raise FileHandlerError(f"Failed to write encrypted file: {str(e)}")
    
    def read_encrypted(self, file_path: str) -> tuple[bytes, bytes, bytes]:
        """Read encrypted file and extract salt, iv, and ciphertext
        
        Args:
            file_path: Path to encrypted file
            
        Returns:
            tuple: (salt, iv, ciphertext)
        """
        try:
            path = Path(file_path)
            if not path.exists():
                raise FileHandlerError(f"File not found: {file_path}")
            
            with open(path, 'rb') as f:
                data = f.read()
            
            if len(data) < self.SALT_SIZE + self.IV_SIZE:
                raise FileHandlerError("Invalid encrypted file format")
            
            salt = data[:self.SALT_SIZE]
            iv = data[self.SALT_SIZE:self.SALT_SIZE + self.IV_SIZE]
            ciphertext = data[self.SALT_SIZE + self.IV_SIZE:]
            
            return salt, iv, ciphertext
        except FileHandlerError:
            raise
        except PermissionError:
            raise FileHandlerError(f"Permission denied: {file_path}")
        except Exception as e:
            raise FileHandlerError(f"Failed to read encrypted file: {str(e)}")
    
    def write_plaintext(self, file_path: str, plaintext: bytes) -> None:
        """Write decrypted plaintext to file
        
        Args:
            file_path: Path to output file
            plaintext: Decrypted data
        """
        try:
            path = Path(file_path)
            path.parent.mkdir(parents=True, exist_ok=True)
            
            with open(path, 'wb') as f:
                f.write(plaintext)
        except PermissionError:
            raise FileHandlerError(f"Permission denied: {file_path}")
        except Exception as e:
            raise FileHandlerError(f"Failed to write plaintext file: {str(e)}")
