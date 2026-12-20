from pathlib import Path
import json
from typing import List
from src.document import Document
from src.index import Index

class PersistenceManager:
    def __init__(self, base_dir: Path):
        self.base_dir = base_dir
        self.docs_dir = self.base_dir / "documents"
        self.indexes_dir = self.base_dir / "indexes"
        self.logs_dir = self.base_dir / "logs"
        self.docs_dir.mkdir(parents=True, exist_ok=True)
        self.indexes_dir.mkdir(parents=True, exist_ok=True)
        self.logs_dir.mkdir(parents=True, exist_ok=True)

    def save_document(self, document: Document) -> None:
        doc_path = self.docs_dir / document.path.name
        doc_path.write_text(document.content, encoding="utf-8")

    def load_documents(self) -> List[Document]:
        documents = []
        for file_path in self.docs_dir.glob("*"):
            if file_path.is_file():
                documents.append(Document.load(file_path))
        return documents

    def save_index(self, index: Index) -> None:
        index_path = self.indexes_dir / (Path(index.document_path).name + ".index.json")
        with index_path.open("w", encoding="utf-8") as f:
            json.dump(index.to_dict(), f, ensure_ascii=False, indent=2)

    def load_indexes(self) -> List[Index]:
        indexes = []
        for file_path in self.indexes_dir.glob("*.index.json"):
            with file_path.open("r", encoding="utf-8") as f:
                data = json.load(f)
                indexes.append(Index.from_dict(data))
        return indexes

    def log_query(self, question: str, answer: str) -> None:
        import datetime
        timestamp = datetime.datetime.now().isoformat().replace(":", "-")
        log_path = self.logs_dir / f"query_{timestamp}.log"
        with log_path.open("w", encoding="utf-8") as f:
            f.write(f"Question: {question}\nAnswer: {answer}\n")
