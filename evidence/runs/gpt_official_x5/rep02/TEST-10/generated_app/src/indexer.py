import os
from typing import List
from embedding_generator import generate_embedding
from persistence import DatabaseManager

class TextFile:
    def __init__(self, path: str):
        self.path = path
        self.segments: List[str] = []

    def read_and_segment(self, max_segment_length: int = 500) -> None:
        with open(self.path, 'r', encoding='utf-8', errors='ignore') as f:
            text = f.read()
        # Simple segmentation by max_segment_length characters
        self.segments = [text[i:i+max_segment_length] for i in range(0, len(text), max_segment_length)]

class Embedding:
    def __init__(self, vector: List[float]):
        self.vector = vector

class Index:
    def __init__(self, db_path: str):
        self.db = DatabaseManager(db_path)

    def index_folder(self, folder_path: str) -> None:
        for root, _, files in os.walk(folder_path):
            for file in files:
                if file.lower().endswith('.txt'):
                    full_path = os.path.join(root, file)
                    self._index_file(full_path)

    def _index_file(self, file_path: str) -> None:
        text_file = TextFile(file_path)
        text_file.read_and_segment()
        file_id = self.db.add_text_file(file_path)
        for idx, segment in enumerate(text_file.segments):
            embedding_vector = generate_embedding(segment)
            self.db.add_embedding(file_id, idx, embedding_vector, segment)

    def close(self):
        self.db.close()
