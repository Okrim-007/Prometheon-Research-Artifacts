import os
import json
from typing import Optional

class DocumentManager:
    def __init__(self, db):
        self.db = db

    def ingest_document(self, file_path: str, metadata: Optional[dict] = None) -> int:
        if not os.path.isfile(file_path):
            raise FileNotFoundError(f"File not found: {file_path}")
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
        metadata_json = json.dumps(metadata) if metadata else None
        with self.db.get_connection() as conn:
            c = conn.cursor()
            c.execute(
                "INSERT OR REPLACE INTO documents (path, content, metadata) VALUES (?, ?, ?)",
                (file_path, content, metadata_json)
            )
            document_id = c.lastrowid
        return document_id

    def get_document(self, document_id: int) -> dict:
        with self.db.get_connection() as conn:
            c = conn.cursor()
            c.execute("SELECT id, path, content, metadata FROM documents WHERE id = ?", (document_id,))
            row = c.fetchone()
            if not row:
                raise ValueError(f"Document with id {document_id} not found")
            id_, path, content, metadata_json = row
            metadata = json.loads(metadata_json) if metadata_json else None
            return {"id": id_, "path": path, "content": content, "metadata": metadata}
