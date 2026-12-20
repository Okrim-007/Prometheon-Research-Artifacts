"""Document indexing orchestration."""
import pathlib
from typing import List
from src.database import Database
from src.embeddings import EmbeddingModel
from src.chunker import chunk_text


class Indexer:
    def __init__(self, db: Database, embedding_model: EmbeddingModel):
        self.db = db
        self.embedding_model = embedding_model

    def index_file(self, file_path: pathlib.Path):
        """Index a single text file."""
        file_path_str = str(file_path.absolute())
        
        if self.db.document_exists(file_path_str):
            print(f"Skipping already indexed: {file_path}")
            return

        try:
            with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                content = f.read()
        except Exception as e:
            print(f"Error reading {file_path}: {e}")
            return

        if not content.strip():
            print(f"Skipping empty file: {file_path}")
            return

        chunks = chunk_text(content)
        if not chunks:
            print(f"No chunks generated for: {file_path}")
            return

        document_id = self.db.insert_document(file_path_str)
        
        for idx, chunk in enumerate(chunks):
            embedding = self.embedding_model.encode(chunk)
            self.db.insert_chunk(document_id, chunk, idx, embedding)
        
        print(f"Indexed {file_path} ({len(chunks)} chunks)")

    def index_folder(self, folder_path: pathlib.Path, extensions: List[str] = None):
        """Recursively index all text files in a folder."""
        if extensions is None:
            extensions = ['.txt', '.md', '.py', '.json', '.csv', '.log']
        
        if not folder_path.exists():
            print(f"Folder does not exist: {folder_path}")
            return

        if not folder_path.is_dir():
            print(f"Not a directory: {folder_path}")
            return

        files_indexed = 0
        for file_path in folder_path.rglob('*'):
            if file_path.is_file() and file_path.suffix.lower() in extensions:
                self.index_file(file_path)
                files_indexed += 1
        
        print(f"Indexing complete. Processed {files_indexed} files.")


def index_folder(folder_path: pathlib.Path, db: Database, embedding_model: EmbeddingModel):
    """Convenience function to index a folder."""
    indexer = Indexer(db, embedding_model)
    indexer.index_folder(folder_path)
