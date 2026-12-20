from typing import List
from file_scanner import scan_folder_for_text_files
from embedding_generator import generate_text_segment_embeddings
from sqlite_index import store_embedding, initialize_database


# We split file content into segments by lines for simplicity

def run_indexing_flow(folder_path: str, db_path: str) -> None:
    initialize_database(db_path)
    text_files = scan_folder_for_text_files(folder_path)
    for text_file in text_files:
        segments = [line.strip() for line in text_file.content.splitlines() if line.strip()]
        embeddings = generate_text_segment_embeddings(segments)
        for idx, (segment, embedding) in enumerate(zip(segments, embeddings)):
            store_embedding(db_path, text_file.path, idx, segment, embedding)
