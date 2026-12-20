import re
from pathlib import Path
from typing import List

def validate_text_file(file_path: Path) -> bool:
    if not file_path.exists():
        return False
    if not file_path.suffix.lower() in ['.txt', '.md']:
        return False
    return True

def format_answer(answer: str, max_length: int = 500) -> str:
    answer = answer.strip()
    if len(answer) > max_length:
        answer = answer[:max_length] + '...'
    return answer

def extract_passages(text: str, query_words: List[str], context_size: int = 100) -> List[str]:
    passages = []
    sentences = re.split(r'[.!?]+', text)
    
    for sentence in sentences:
        sentence = sentence.strip()
        if not sentence:
            continue
        if any(word.lower() in sentence.lower() for word in query_words):
            passages.append(sentence)
    
    return passages[:5]

def rank_passages(passages: List[str], query_words: List[str]) -> List[tuple]:
    ranked = []
    for passage in passages:
        score = sum(passage.lower().count(word.lower()) for word in query_words)
        ranked.append((passage, score))
    
    return sorted(ranked, key=lambda x: x[1], reverse=True)
