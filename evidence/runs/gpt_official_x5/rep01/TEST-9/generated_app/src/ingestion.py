import os
import datetime
import persistence


def parse_document(file_path: str) -> dict:
    """Parse a text document and return its metadata and content."""
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()
    stat = os.stat(file_path)
    metadata = {
        'path': file_path,
        'filename': os.path.basename(file_path),
        'size': stat.st_size,
        'modified': datetime.datetime.fromtimestamp(stat.st_mtime),
        'ingested_at': datetime.datetime.utcnow(),
    }
    return {'metadata': metadata, 'content': content}


def ingest_documents(directory: str) -> list:
    """Ingest all text documents from a directory into the system."""
    ingested = []
    for root, _, files in os.walk(directory):
        for file in files:
            if file.lower().endswith('.txt'):
                full_path = os.path.join(root, file)
                parsed = parse_document(full_path)
                persistence.store_document(parsed['metadata'], parsed['content'])
                ingested.append(parsed['metadata'])
    return ingested
