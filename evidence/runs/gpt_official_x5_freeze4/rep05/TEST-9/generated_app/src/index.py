from dataclasses import dataclass, field
from typing import List, Dict, Optional
from pathlib import Path
import json
from src.document import Document

@dataclass
class Index:
    document_path: str
    tokens: List[str] = field(default_factory=list)

    def to_dict(self) -> dict:
        return {
            "document_path": self.document_path,
            "tokens": self.tokens,
        }

    @classmethod
    def from_dict(cls, data: dict) -> "Index":
        return cls(document_path=data["document_path"], tokens=data["tokens"])

class IndexManager:
    def __init__(self, storage_dir: Path):
        self.storage_dir = storage_dir
        self.storage_dir.mkdir(parents=True, exist_ok=True)

    def create_index(self, document: Document) -> Index:
        # Simple tokenization by whitespace
        tokens = document.content.split()
        return Index(document_path=str(document.path), tokens=tokens)

    def save_index(self, index: Index) -> None:
        index_path = self.storage_dir / (Path(index.document_path).name + ".index.json")
        with index_path.open("w", encoding="utf-8") as f:
            json.dump(index.to_dict(), f, ensure_ascii=False, indent=2)

    def load_index(self, document_path: str) -> Index | None:
        index_path = self.storage_dir / (Path(document_path).name + ".index.json")
        if not index_path.exists():
            return None
        with index_path.open("r", encoding="utf-8") as f:
            data = json.load(f)
        return Index.from_dict(data)
