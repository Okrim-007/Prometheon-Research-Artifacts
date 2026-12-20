import os
import json
from typing import List, Dict, Optional

class DocumentStore:
    def __init__(self, document_dir: str):
        self.document_dir = document_dir
        os.makedirs(self.document_dir, exist_ok=True)

    def list_documents(self) -> List[str]:
        return [f for f in os.listdir(self.document_dir) if os.path.isfile(os.path.join(self.document_dir, f))]

    def load_document(self, filename: str) -> Optional[str]:
        path = os.path.join(self.document_dir, filename)
        if not os.path.isfile(path):
            return None
        with open(path, 'r', encoding='utf-8') as f:
            return f.read()

    def save_document(self, filename: str, content: str) -> None:
        path = os.path.join(self.document_dir, filename)
        with open(path, 'w', encoding='utf-8') as f:
            f.write(content)

class IndexStore:
    def __init__(self, index_dir: str):
        self.index_dir = index_dir
        os.makedirs(self.index_dir, exist_ok=True)

    def save_index(self, index_name: str, index_data: Dict) -> None:
        path = os.path.join(self.index_dir, f'{index_name}.json')
        with open(path, 'w', encoding='utf-8') as f:
            json.dump(index_data, f, ensure_ascii=False, indent=2)

    def load_index(self, index_name: str) -> Optional[Dict]:
        path = os.path.join(self.index_dir, f'{index_name}.json')
        if not os.path.isfile(path):
            return None
        with open(path, 'r', encoding='utf-8') as f:
            return json.load(f)

class QueryStore:
    def __init__(self, query_log_path: str):
        self.query_log_path = query_log_path

    def log_query(self, query: str, answer: str) -> None:
        with open(self.query_log_path, 'a', encoding='utf-8') as f:
            f.write(f'Q: {query}\nA: {answer}\n---\n')
