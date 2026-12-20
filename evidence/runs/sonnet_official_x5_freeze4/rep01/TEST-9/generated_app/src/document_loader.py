from pathlib import Path
import hashlib
from typing import Tuple

def compute_file_hash(file_path: Path) -> str:
    hasher = hashlib.sha256()
    with open(file_path, 'rb') as f:
        while chunk := f.read(8192):
            hasher.update(chunk)
    return hasher.hexdigest()

def extract_text(file_path: Path) -> str:
    suffix = file_path.suffix.lower()
    if suffix == '.txt':
        with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
            return f.read()
    elif suffix in ['.md', '.py', '.json', '.xml', '.html', '.csv']:
        with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
            return f.read()
    else:
        raise ValueError(f"Unsupported file format: {suffix}")

def load_document(file_path: Path) -> Tuple[str, str]:
    if not file_path.exists():
        raise FileNotFoundError(f"File not found: {file_path}")
    
    file_hash = compute_file_hash(file_path)
    text = extract_text(file_path)
    return text, file_hash
