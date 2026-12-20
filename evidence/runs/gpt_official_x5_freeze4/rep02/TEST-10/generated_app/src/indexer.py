from typing import List
from file_scanner import scan_folder_for_text_files, TextFile
from embedding_generator import generate_embedding
from database import store_embedding, initialize_database


def run_indexing_flow(folder_path: str, db_path: str) -> None:
    initialize_database(db_path)
    text_files: List[TextFile] = scan_folder_for_text_files(folder_path)
    for text_file in text_files:
        embedding = generate_embedding(text_file.content)
        store_embedding(db_path, text_file.path, text_file.content, embedding)
