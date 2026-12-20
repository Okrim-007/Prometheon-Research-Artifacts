import re
from pathlib import Path

def validate_text_file(file_path: str) -> bool:
    """Validate that file exists and is readable text."""
    try:
        path = Path(file_path)
        if not path.exists():
            return False
        if not path.is_file():
            return False
        with open(path, 'r', encoding='utf-8') as f:
            f.read(100)
        return True
    except Exception:
        return False

def format_answer(text: str, max_length: int = 500) -> str:
    """Format answer text for display."""
    text = text.strip()
    if len(text) > max_length:
        text = text[:max_length] + "..."
    return text

def calculate_relevance_score(query_words: list, text: str) -> float:
    """Calculate relevance score based on word matches."""
    if not query_words or not text:
        return 0.0
    text_lower = text.lower()
    matches = sum(1 for word in query_words if word.lower() in text_lower)
    return matches / len(query_words) if query_words else 0.0
