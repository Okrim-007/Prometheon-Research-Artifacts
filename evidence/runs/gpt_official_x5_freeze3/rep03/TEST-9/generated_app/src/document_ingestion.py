import os
import datetime
from typing import List
from models import Document

def ingest_documents(directory: str) -> List[Document]:
    documents = []
    doc_id = 1
    for root, _, files in os.walk(directory):
        for file in files:
            if file.lower().endswith('.txt'):
                path = os.path.join(root, file)
                with open(path, 'r', encoding='utf-8') as f:
                    content = f.read()
                created_at = datetime.datetime.fromtimestamp(os.path.getctime(path))
                document = Document(
                    id=doc_id,
                    title=file,
                    path=path,
                    content=content,
                    created_at=created_at
                )
                documents.append(document)
                doc_id += 1
    return documents
