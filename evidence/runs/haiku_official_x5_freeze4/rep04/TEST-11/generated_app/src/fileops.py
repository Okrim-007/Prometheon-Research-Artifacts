import os
from pathlib import Path

def validate_file_path(file_path):
    path = Path(file_path).resolve()
    if not path.exists():
        raise FileNotFoundError(f"File not found: {file_path}")
    if not path.is_file():
        raise ValueError(f"Path is not a file: {file_path}")
    return path

def read_file(file_path):
    path = validate_file_path(file_path)
    with open(path, 'rb') as f:
        return f.read()

def write_file(file_path, data):
    path = Path(file_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, 'wb') as f:
        f.write(data)

def get_output_path(input_path, suffix):
    path = Path(input_path)
    return path.parent / f"{path.stem}{suffix}{path.suffix}"
