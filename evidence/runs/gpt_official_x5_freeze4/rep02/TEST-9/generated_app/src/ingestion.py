import os
from datetime import datetime
from typing import List
from src.models import Document

def ingest_documents(directory: str) -> List[Document]:
    documents = []
    doc_id = 1
    for root, _, files in os.walk(directory):
        for file in sorted(files):
            if file.lower().endswith('.txt'):
                path = os.path.join(root, file)
                with open(path, 'r', encoding='utf-8') as f:
                    content = f.read()
                created_at = datetime.fromtimestamp(os.path.getctime(path))
                documents.append(Document(id=doc_id, path=path, content=content, created_at=created_at))
                doc_id += 1
    return documents
