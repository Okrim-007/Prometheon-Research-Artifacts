import os
from typing import List, Tuple


def scan_folder(folder_path: str) -> List[str]:
    """Scan a folder recursively and return a list of text file paths."""
    text_files = []
    for root, _, files in os.walk(folder_path):
        for file in files:
            if file.lower().endswith('.txt'):
                text_files.append(os.path.join(root, file))
    return text_files


def read_text_file(file_path: str) -> str:
    """Read the entire content of a text file."""
    with open(file_path, 'r', encoding='utf-8') as f:
        return f.read()


def split_text_into_chunks(text: str, max_chunk_size: int = 500) -> List[str]:
    """Split text into chunks of approximately max_chunk_size characters, trying to split at paragraph boundaries."""
    paragraphs = text.split('\n\n')
    chunks = []
    current_chunk = []
    current_length = 0

    for para in paragraphs:
        para = para.strip()
        if not para:
            continue
        para_len = len(para)
        if current_length + para_len + 2 <= max_chunk_size:
            current_chunk.append(para)
            current_length += para_len + 2  # account for paragraph breaks
        else:
            if current_chunk:
                chunks.append('\n\n'.join(current_chunk))
            if para_len > max_chunk_size:
                # Split large paragraph forcibly
                for i in range(0, para_len, max_chunk_size):
                    chunks.append(para[i:i+max_chunk_size])
                current_chunk = []
                current_length = 0
            else:
                current_chunk = [para]
                current_length = para_len

    if current_chunk:
        chunks.append('\n\n'.join(current_chunk))

    return chunks
