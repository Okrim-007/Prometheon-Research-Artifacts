from typing import Dict, Optional
from src.persistence import DocumentStore

class DocumentLoader:
    def __init__(self, document_store: DocumentStore):
        self.document_store = document_store

    def load(self, filename: str) -> Optional[str]:
        return self.document_store.load_document(filename)


def parse_document(content: str) -> Dict[str, str]:
    # Simple parser: returns dict with 'content' and 'metadata'
    # For this example, metadata is empty
    return {
        'content': content,
        'metadata': ''
    }
