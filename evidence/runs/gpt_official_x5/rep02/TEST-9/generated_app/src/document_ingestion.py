import os
import json
import sqlite3
from typing import List, Dict, Tuple

DOCUMENTS_DIR = 'documents'


def parse_document(file_path: str) -> Tuple[str, str, Dict]:
    """Parse a document file to extract content and metadata.

    Returns:
        doc_id: str - unique document identifier (filename without extension)
        content: str - text content of the document
        metadata: dict - metadata dictionary
    """
    doc_id = os.path.splitext(os.path.basename(file_path))[0]
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()
    # For simplicity, metadata is empty or minimal
    metadata = {
        'filename': os.path.basename(file_path),
        'length': len(content)
    }
    return doc_id, content, metadata


def ingest_documents() -> List[Tuple[str, str, Dict]]:
    """Load all text documents from DOCUMENTS_DIR, parse them, and return list of parsed docs.

    Returns:
        List of tuples (doc_id, content, metadata)
    """
    if not os.path.exists(DOCUMENTS_DIR):
        os.makedirs(DOCUMENTS_DIR)
    parsed_docs = []
    for filename in os.listdir(DOCUMENTS_DIR):
        if filename.lower().endswith('.txt'):
            file_path = os.path.join(DOCUMENTS_DIR, filename)
            doc_id, content, metadata = parse_document(file_path)
            parsed_docs.append((doc_id, content, metadata))
    return parsed_docs
