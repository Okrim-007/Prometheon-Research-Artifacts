import os
from pathlib import Path
from typing import List, Tuple

from src.database import init_database, store_document, store_chunk
from src.embeddings import get_model, generate_embedding
from src.config import CHUNK_SIZE, CHUNK_OVERLAP


class Indexer:
    """Handles folder scanning and document indexing."""

    def __init__(self):
        self.model = get_model()

    def chunk_text(self, text: str, chunk_size: int = CHUNK_SIZE, overlap: int = CHUNK_OVERLAP) -> List[str]:
        """Split text into overlapping chunks."""
        if len(text) <= chunk_size:
            return [text]

        chunks = []
        start = 0
        while start < len(text):
            end = start + chunk_size
            chunk = text[start:end]
            chunks.append(chunk)
            start += chunk_size - overlap

        return chunks

    def index_file(self, file_path: Path) -> Tuple[int, int]:
        """Index a single file. Returns (document_id, chunk_count)."""
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
        except UnicodeDecodeError:
            # Try with different encoding
            try:
                with open(file_path, 'r', encoding='latin-1') as f:
                    content = f.read()
            except Exception as e:
                print(f"Error reading {file_path}: {e}")
                return -1, 0
        except Exception as e:
            print(f"Error reading {file_path}: {e}")
            return -1, 0

        # Store document
        file_size = file_path.stat().st_size
        doc_id = store_document(str(file_path), file_size)

        # Chunk and embed
        chunks = self.chunk_text(content)
        for idx, chunk in enumerate(chunks):
            if chunk.strip():  # Skip empty chunks
                embedding = generate_embedding(chunk)
                store_chunk(doc_id, idx, chunk, embedding)

        return doc_id, len(chunks)

    def index_folder(self, folder_path: str) -> dict:
        """Index all text files in a folder recursively."""
        folder = Path(folder_path)
        if not folder.exists():
            raise FileNotFoundError(f"Folder not found: {folder_path}")

        # Initialize database
        init_database()

        # Collect all text files
        text_extensions = {'.txt', '.md', '.py', '.js', '.java', '.c', '.cpp', '.h', '.cs', '.rb', '.go', '.rs', '.json', '.xml', '.html', '.css', '.sql'}
        text_files = []
        for ext in text_extensions:
            text_files.extend(folder.rglob(f'*{ext}'))

        # For TF-IDF fallback, collect all content first
        if not self.model.use_transformer:
            all_contents = []
            for file_path in text_files:
                try:
                    with open(file_path, 'r', encoding='utf-8') as f:
                        all_contents.append(f.read())
                except:
                    try:
                        with open(file_path, 'r', encoding='latin-1') as f:
                            all_contents.append(f.read())
                    except:
                        pass
            if all_contents:
                self.model.fit_vocabulary(all_contents)

        # Index each file
        total_docs = 0
        total_chunks = 0
        for file_path in text_files:
            doc_id, chunk_count = self.index_file(file_path)
            if doc_id > 0:
                total_docs += 1
                total_chunks += chunk_count
                print(f"Indexed: {file_path} ({chunk_count} chunks)")

        return {
            'total_documents': total_docs,
            'total_chunks': total_chunks,
            'files_processed': len(text_files)
        }
