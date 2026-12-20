from typing import Iterator
from file_scanner import scan_folder_for_text_files
from text_chunker import chunk_text
from embedding_generator import generate_embedding
from sqlite_index import store_embedding


def run_indexing_flow(folder_path: str, db_path: str) -> None:
    """Scan folder, chunk text files, generate embeddings, and store in SQLite index."""
    for text_file in scan_folder_for_text_files(folder_path):
        chunks = chunk_text(text_file.content)
        for idx, chunk in enumerate(chunks):
            embedding = generate_embedding(chunk)
            store_embedding(db_path, text_file.path, idx, chunk, embedding)
