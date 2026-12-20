import os
from src.persistence import save_document

def ingest_documents(directory: str) -> None:
    for filename in os.listdir(directory):
        if filename.endswith('.txt'):
            doc_id = os.path.splitext(filename)[0]
            path = os.path.join(directory, filename)
            with open(path, 'r', encoding='utf-8') as f:
                content = f.read()
            save_document(doc_id, content)
