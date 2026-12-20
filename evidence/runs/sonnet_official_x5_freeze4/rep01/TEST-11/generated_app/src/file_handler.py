"""File I/O handler for encryption/decryption operations."""

from pathlib import Path
import os
from typing import Optional


class FileHandler:
    """Handles file I/O operations for reading plaintext and encrypted files."""
    
    @staticmethod
    def read_file(file_path: str) -> bytes:
        """Read binary data from a file.
        
        Args:
            file_path: Path to the file to read
            
        Returns:
            File contents as bytes
            
        Raises:
            IOError: If file cannot be read
            FileNotFoundError: If file does not exist
        """
        path = Path(file_path)
        
        if not path.exists():
            raise FileNotFoundError(f"File not found: {file_path}")
        
        if not path.is_file():
            raise IOError(f"Not a file: {file_path}")
        
        try:
            with open(path, 'rb') as f:
                return f.read()
        except Exception as e:
            raise IOError(f"Failed to read file {file_path}: {e}")
    
    @staticmethod
    def write_file(file_path: str, data: bytes) -> None:
        """Write binary data to a file.
        
        Args:
            file_path: Path to the file to write
            data: Binary data to write
            
        Raises:
            IOError: If file cannot be written
        """
        path = Path(file_path)
        
        # Create parent directories if they don't exist
        path.parent.mkdir(parents=True, exist_ok=True)
        
        try:
            with open(path, 'wb') as f:
                f.write(data)
        except Exception as e:
            raise IOError(f"Failed to write file {file_path}: {e}")
    
    @staticmethod
    def validate_path(file_path: str) -> bool:
        """Validate that a file path is accessible.
        
        Args:
            file_path: Path to validate
            
        Returns:
            True if path is valid and accessible
        """
        try:
            path = Path(file_path)
            # Check if parent directory exists or can be created
            if path.exists():
                return path.is_file()
            else:
                return path.parent.exists() or path.parent.parent.exists()
        except Exception:
            return False
