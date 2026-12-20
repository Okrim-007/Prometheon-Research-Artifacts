import os
from typing import List, Tuple

def scan_folder_for_text_files(folder_path: str) -> List[str]:
    """Scan the given folder recursively and return a list of paths to text files."""
    text_files = []
    for root, _, files in os.walk(folder_path):
        for file in files:
            if file.lower().endswith('.txt'):
                text_files.append(os.path.join(root, file))
    return text_files


def read_text_file(file_path: str) -> str:
    """Read the content of a text file and return it as a string."""
    with open(file_path, 'r', encoding='utf-8') as f:
        return f.read()
