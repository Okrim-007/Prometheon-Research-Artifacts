import os
import datetime
from src.embedding import generate_embedding
from src.persistence import save_embedding, save_text_file_metadata


def chunk_text_file(text: str, max_chunk_size: int = 500) -> list[str]:
    """Split text into chunks of max_chunk_size characters, trying to split at newlines or spaces."""
    chunks = []
    start = 0
    length = len(text)
    while start < length:
        end = min(start + max_chunk_size, length)
        # Try to break at newline or space before end
        break_pos = text.rfind('\n', start, end)
        if break_pos == -1 or break_pos < start:
            break_pos = text.rfind(' ', start, end)
        if break_pos == -1 or break_pos < start:
            break_pos = end
        else:
            break_pos += 1
        chunk = text[start:break_pos].strip()
        if chunk:
            chunks.append(chunk)
        start = break_pos
    return chunks


def index_folder(folder_path: str) -> None:
    """Scan folder for text files, read and chunk contents, generate embeddings, and store in DB."""
    for root, _, files in os.walk(folder_path):
        for file in files:
            if not file.lower().endswith('.txt'):
                continue
            full_path = os.path.join(root, file)
            rel_path = os.path.relpath(full_path, folder_path)
            last_modified = os.path.getmtime(full_path)
            text_file_id = save_text_file_metadata(rel_path, last_modified)
            with open(full_path, 'r', encoding='utf-8') as f:
                text = f.read()
            chunks = chunk_text_file(text)
            for idx, chunk in enumerate(chunks):
                embedding = generate_embedding(chunk)
                save_embedding(text_file_id, idx, embedding, chunk)
