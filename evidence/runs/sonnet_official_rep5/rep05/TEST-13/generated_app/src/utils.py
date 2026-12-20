from datetime import datetime
import os


def get_iso_timestamp() -> str:
    return datetime.now().isoformat()


def safe_file_write(filepath: str, content: str) -> None:
    try:
        os.makedirs(os.path.dirname(filepath), exist_ok=True)
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)
    except Exception as e:
        raise IOError(f"Failed to write file {filepath}: {e}")


def safe_file_read(filepath: str) -> str:
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            return f.read()
    except Exception as e:
        raise IOError(f"Failed to read file {filepath}: {e}")
