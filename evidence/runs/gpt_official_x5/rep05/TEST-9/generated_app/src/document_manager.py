import os
import json
from typing import List, Optional

DOCUMENTS_DIR = os.path.join(os.path.dirname(__file__), '..', 'documents')

os.makedirs(DOCUMENTS_DIR, exist_ok=True)


def ingest_documents(source_dir: str) -> None:
    """Ingest all .txt files from source_dir into the local documents directory."""
    if not os.path.isdir(source_dir):
        raise FileNotFoundError(f"Source directory '{source_dir}' does not exist.")

    for filename in os.listdir(source_dir):
        if filename.lower().endswith('.txt'):
            src_path = os.path.join(source_dir, filename)
            dst_path = os.path.join(DOCUMENTS_DIR, filename)
            with open(src_path, 'r', encoding='utf-8') as fsrc, open(dst_path, 'w', encoding='utf-8') as fdst:
                content = fsrc.read()
                fdst.write(content)


def list_documents() -> List[str]:
    """Return a list of document filenames stored locally."""
    return sorted([f for f in os.listdir(DOCUMENTS_DIR) if f.lower().endswith('.txt')])


def get_document_content(filename: str) -> Optional[str]:
    """Return the content of the specified document or None if not found."""
    path = os.path.join(DOCUMENTS_DIR, filename)
    if not os.path.isfile(path):
        return None
    with open(path, 'r', encoding='utf-8') as f:
        return f.read()
