import os
from dataclasses import dataclass
from typing import List

@dataclass(frozen=True)
class TextFile:
    path: str
    content: str

def scan_folder_for_text_files(folder_path: str) -> List[TextFile]:
    text_files = []
    for root, _, files in os.walk(folder_path):
        for file in files:
            if file.lower().endswith('.txt'):
                full_path = os.path.join(root, file)
                with open(full_path, 'r', encoding='utf-8') as f:
                    content = f.read()
                text_files.append(TextFile(path=full_path, content=content))
    return text_files
