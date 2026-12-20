"""Manages file I/O operations for reading plaintext and encrypted files."""

import os
from pathlib import Path


class FileHandler:
    """Handles file reading and writing operations."""
    
    @staticmethod
    def read_file(file_path: str) -> bytes:
        """Read binary data from a file.
        
        Args:
            file_path: Path to the input file
            
        Returns:
            File contents as bytes
            
        Raises:
            FileNotFoundError: If the file does not exist
            PermissionError: If the file cannot be read
        """
        path = Path(file_path)
        
        if not path.exists():
            raise FileNotFoundError(f"Input file not found: {file_path}")
        
        if not path.is_file():
            raise ValueError(f"Path is not a file: {file_path}")
        
        try:
            with open(path, 'rb') as f:
                return f.read()
        except PermissionError:
            raise PermissionError(f"Permission denied reading file: {file_path}")
        except Exception as e:
            raise IOError(f"Error reading file {file_path}: {e}")
    
    @staticmethod
    def write_file(file_path: str, data: bytes) -> None:
        """Write binary data to a file.
        
        Args:
            file_path: Path to the output file
            data: Binary data to write
            
        Raises:
            PermissionError: If the file cannot be written
        """
        path = Path(file_path)
        
        # Ensure parent directory exists
        path.parent.mkdir(parents=True, exist_ok=True)
        
        try:
            with open(path, 'wb') as f:
                f.write(data)
        except PermissionError:
            raise PermissionError(f"Permission denied writing file: {file_path}")
        except Exception as e:
            raise IOError(f"Error writing file {file_path}: {e}")
    
    @staticmethod
    def validate_output_path(file_path: str) -> None:
        """Validate that an output path is writable.
        
        Args:
            file_path: Path to validate
            
        Raises:
            PermissionError: If the path is not writable
        """
        path = Path(file_path)
        
        # Check if parent directory exists or can be created
        parent = path.parent
        if parent.exists() and not os.access(parent, os.W_OK):
            raise PermissionError(f"Output directory is not writable: {parent}")
