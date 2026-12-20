import os
import datetime
from persistence import save_document

def ingest_documents(directory_path: str) -> int:
    """Locate, read, parse local text documents and store their metadata and content in the persistence layer."""
    count = 0
    for root, _, files in os.walk(directory_path):
        for filename in files:
            if filename.lower().endswith('.txt'):
                filepath = os.path.join(root, filename)
                with open(filepath, 'r', encoding='utf-8') as f:
                    content = f.read()
                metadata = {
                    'filename': filename,
                    'filepath': filepath,
                    'ingested_at': datetime.datetime.utcnow().isoformat() + 'Z'
                }
                save_document(metadata, content)
                count += 1
    return count
