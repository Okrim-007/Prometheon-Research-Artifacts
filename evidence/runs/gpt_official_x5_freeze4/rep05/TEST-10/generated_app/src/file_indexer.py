import os
from typing import List, Tuple

CHUNK_SIZE = 500  # characters


def scan_folder(folder_path: str) -> List[str]:
    """Scan the folder recursively and return a list of text file paths."""
    text_files = []
    for root, _, files in os.walk(folder_path):
        for file in files:
            if file.lower().endswith('.txt'):
                text_files.append(os.path.join(root, file))
    return text_files


def read_and_chunk_file(file_path: str) -> List[Tuple[str, int, int]]:
    """Read a text file and chunk its content into pieces of CHUNK_SIZE characters.

    Returns a list of tuples (chunk_text, start_pos, end_pos).
    """
    chunks = []
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()

    start = 0
    length = len(content)
    while start < length:
        end = min(start + CHUNK_SIZE, length)
        chunk_text = content[start:end]
        chunks.append((chunk_text, start, end))
        start = end
    return chunks
