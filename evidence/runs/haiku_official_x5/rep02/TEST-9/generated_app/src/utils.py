import os
from pathlib import Path

def validate_text_file(file_path: str) -> bool:
    path = Path(file_path)
    if not path.exists():
        return False
    if not path.is_file():
        return False
    if path.suffix.lower() not in ['.txt', '.md', '.text']:
        return False
    return True

def read_file_safe(file_path: str) -> str:
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            return f.read()
    except Exception as e:
        raise IOError(f"Failed to read file: {e}")

def format_answer(answer: str, max_length: int = 500) -> str:
    if len(answer) > max_length:
        return answer[:max_length] + "..."
    return answer

def calculate_relevance(query_words: list, doc_words: dict) -> float:
    if not query_words or not doc_words:
        return 0.0
    matches = sum(doc_words.get(word, 0) for word in query_words)
    total_words = sum(doc_words.values())
    if total_words == 0:
        return 0.0
    return matches / total_words
