import os
from dataclasses import dataclass
from typing import Iterator

@dataclass(frozen=True)
class TextFile:
    path: str
    content: str

def scan_folder_for_text_files(folder_path: str) -> Iterator[TextFile]:
    for root, _, files in os.walk(folder_path):
        for file in files:
            if file.lower().endswith('.txt'):
                full_path = os.path.join(root, file)
                with open(full_path, 'r', encoding='utf-8') as f:
                    content = f.read()
                yield TextFile(path=full_path, content=content)
