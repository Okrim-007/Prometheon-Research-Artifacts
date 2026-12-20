import os
from typing import NamedTuple, List

class TextFile(NamedTuple):
    path: str
    content: str

def scan_folder_for_text_files(folder_path: str) -> List[TextFile]:
    text_files = []
    for root, _, files in os.walk(folder_path):
        for file in files:
            if file.lower().endswith('.txt'):
                full_path = os.path.join(root, file)
                try:
                    with open(full_path, 'r', encoding='utf-8') as f:
                        content = f.read()
                    text_files.append(TextFile(path=full_path, content=content))
                except Exception:
                    # Skip files that cannot be read
                    pass
    return text_files
