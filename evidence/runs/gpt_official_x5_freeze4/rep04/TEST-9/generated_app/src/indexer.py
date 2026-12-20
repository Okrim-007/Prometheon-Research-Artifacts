import struct
import hashlib
from typing import List
from src.document_manager import DocumentManager
from src.persistence import PersistenceLayer

class Indexer:
    def __init__(self, persistence: PersistenceLayer, document_manager: DocumentManager):
        self.persistence = persistence
        self.document_manager = document_manager

    def _vectorize(self, text: str) -> bytes:
        # Simple deterministic vectorization: hash text and convert to fixed-length vector
        # For demonstration, create a vector of 128 floats derived from SHA256 hash
        hash_bytes = hashlib.sha256(text.encode('utf-8')).digest()
        # Repeat hash_bytes to fill 128 floats (512 bytes)
        repeated = (hash_bytes * ((128 * 4) // len(hash_bytes) + 1))[:128*4]
        vector = struct.pack('128f', *[float(b) for b in repeated])
        return vector

    def index_document(self, filename: str) -> None:
        doc = self.document_manager.get_document(filename)
        if doc is None:
            raise FileNotFoundError(f"Document '{filename}' not found.")
        content = doc["content"]
        vector = self._vectorize(content)
        self.persistence.insert_index(doc["id"], vector)

    def index_all_documents(self) -> None:
        # Index all documents in persistence
        c = self.persistence.conn.cursor()
        c.execute("SELECT id, path, content FROM documents")
        for doc_id, path, content in c.fetchall():
            vector = self._vectorize(content)
            self.persistence.insert_index(doc_id, vector)
