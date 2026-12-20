import os
from typing import NamedTuple, Iterator

class TextFile(NamedTuple):
    path: str
    content: str

def scan_folder_for_text_files(folder_path: str) -> Iterator[TextFile]:
    """Scan the given folder recursively for text files and yield TextFile entities."""
    for root, _, files in os.walk(folder_path):
        for file in files:
            if file.lower().endswith('.txt'):
                full_path = os.path.join(root, file)
                try:
                    with open(full_path, 'r', encoding='utf-8') as f:
                        content = f.read()
                    yield TextFile(path=full_path, content=content)
                except (OSError, UnicodeDecodeError):
                    # Skip files that cannot be read as utf-8 text
                    continue
