"""File I/O operations for binary data with error handling."""
import os
from pathlib import Path
from typing import Optional


def validate_file_path(file_path: str, must_exist: bool = True) -> Path:
    """Validate and convert file path to Path object.
    
    Args:
        file_path: String path to validate
        must_exist: If True, raise error if file doesn't exist
    
    Returns:
        Validated Path object
    
    Raises:
        FileNotFoundError: If must_exist=True and file doesn't exist
        ValueError: If path is invalid
    """
    try:
        path = Path(file_path).resolve()
    except (ValueError, OSError) as e:
        raise ValueError(f"Invalid file path: {file_path}") from e
    
    if must_exist and not path.exists():
        raise FileNotFoundError(f"File not found: {file_path}")
    
    if must_exist and not path.is_file():
        raise ValueError(f"Path is not a file: {file_path}")
    
    return path


def read_file_binary(file_path: str) -> bytes:
    """Read binary data from file.
    
    Args:
        file_path: Path to file to read
    
    Returns:
        Binary file contents
    
    Raises:
        FileNotFoundError: If file doesn't exist
        PermissionError: If file cannot be read
        OSError: For other I/O errors
    """
    path = validate_file_path(file_path, must_exist=True)
    
    try:
        with open(path, 'rb') as f:
            return f.read()
    except PermissionError as e:
        raise PermissionError(f"Permission denied reading file: {file_path}") from e
    except OSError as e:
        raise OSError(f"Error reading file: {file_path}") from e


def write_file_binary(file_path: str, data: bytes) -> None:
    """Write binary data to file.
    
    Args:
        file_path: Path to file to write
        data: Binary data to write
    
    Raises:
        PermissionError: If file cannot be written
        OSError: For other I/O errors
    """
    path = Path(file_path).resolve()
    
    # Create parent directories if they don't exist
    path.parent.mkdir(parents=True, exist_ok=True)
    
    try:
        with open(path, 'wb') as f:
            f.write(data)
    except PermissionError as e:
        raise PermissionError(f"Permission denied writing file: {file_path}") from e
    except OSError as e:
        raise OSError(f"Error writing file: {file_path}") from e
