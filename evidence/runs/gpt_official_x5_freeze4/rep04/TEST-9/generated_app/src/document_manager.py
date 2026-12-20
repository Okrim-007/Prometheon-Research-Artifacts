import os
import json
from typing import Optional
from src.persistence import PersistenceLayer

class DocumentManager:
    def __init__(self, persistence: PersistenceLayer, documents_dir: str = "documents"):
        self.persistence = persistence
        self.documents_dir = documents_dir
        if not os.path.exists(self.documents_dir):
            os.makedirs(self.documents_dir)

    def load_document(self, filename: str) -> Optional[str]:
        path = os.path.join(self.documents_dir, filename)
        if not os.path.isfile(path):
            return None
        with open(path, "r", encoding="utf-8") as f:
            content = f.read()
        return content

    def save_document(self, filename: str, content: str, metadata: Optional[dict] = None) -> int:
        path = os.path.join(self.documents_dir, filename)
        with open(path, "w", encoding="utf-8") as f:
            f.write(content)
        metadata_json = json.dumps(metadata) if metadata else None
        doc_id = self.persistence.insert_document(path, content, metadata_json)
        return doc_id

    def get_document(self, filename: str) -> Optional[dict]:
        path = os.path.join(self.documents_dir, filename)
        doc = self.persistence.get_document_by_path(path)
        if doc is None:
            return None
        doc_id, path, content, metadata_json = doc
        metadata = json.loads(metadata_json) if metadata_json else None
        return {"id": doc_id, "path": path, "content": content, "metadata": metadata}
