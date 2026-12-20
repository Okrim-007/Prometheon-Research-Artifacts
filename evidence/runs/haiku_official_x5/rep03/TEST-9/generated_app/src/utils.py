import os
from pathlib import Path

def validate_text_file(filepath: str) -> bool:
    """Validate that file exists and is readable."""
    try:
        path = Path(filepath)
        return path.exists() and path.is_file() and path.suffix.lower() in ['.txt', '.md']
    except Exception:
        return False

def read_file_content(filepath: str) -> str:
    """Read and return file content."""
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            return f.read()
    except Exception as e:
        return f"Error reading file: {str(e)}"

def format_answer(answer: str, max_length: int = 500) -> str:
    """Format answer for display."""
    if len(answer) > max_length:
        return answer[:max_length] + "..."
    return answer
