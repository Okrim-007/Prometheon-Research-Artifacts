from typing import Iterator
from src.file_scanner import scan_folder_for_text_files
from src.text_chunker import chunk_text
from src.embedding_generator import generate_embedding
from src.sqlite_index import store_embedding


def run_indexing_flow(folder_path: str) -> None:
    for text_file in scan_folder_for_text_files(folder_path):
        for chunk in chunk_text(text_file):
            embedding = generate_embedding(chunk)
            store_embedding(chunk, embedding, text_file.path)
