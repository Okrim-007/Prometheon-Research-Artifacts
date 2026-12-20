import os
from typing import NamedTuple, Iterator

class TextFile(NamedTuple):
    path: str
    content: str

def scan_folder_for_text_files(folder_path: str) -> Iterator[TextFile]:
    """Scan the specified folder recursively for .txt files and yield TextFile entities."""
    for root, _, files in os.walk(folder_path):
        for file in files:
            if file.lower().endswith('.txt'):
                full_path = os.path.join(root, file)
                yield TextFile(path=full_path, content=read_text_file(full_path))

def read_text_file(file_path: str) -> str:
    with open(file_path, 'r', encoding='utf-8') as f:
        return f.read()
