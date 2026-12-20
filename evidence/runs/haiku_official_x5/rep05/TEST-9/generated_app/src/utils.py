import re
from pathlib import Path
from typing import List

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

def format_answer(answer: str) -> str:
    """Format answer text for display."""
    return answer.strip() if answer else "No answer found."

def extract_passages(content: str, keywords: List[str], context_words: int = 20) -> List[str]:
    """Extract passages containing keywords with context."""
    passages = []
    words = content.split()
    for i, word in enumerate(words):
        if any(kw.lower() in word.lower() for kw in keywords):
            start = max(0, i - context_words)
            end = min(len(words), i + context_words + 1)
            passage = ' '.join(words[start:end])
            passages.append(passage)
    return passages

def calculate_relevance(content: str, keywords: List[str]) -> float:
    """Calculate relevance score based on keyword frequency."""
    if not content or not keywords:
        return 0.0
    content_lower = content.lower()
    matches = sum(content_lower.count(kw.lower()) for kw in keywords)
    word_count = len(content.split())
    return matches / word_count if word_count > 0 else 0.0
