from dataclasses import dataclass
from pathlib import Path
from typing import Optional
import datetime

@dataclass
class Document:
    path: Path
    content: str
    last_modified: datetime.datetime

    @classmethod
    def load(cls, path: Path) -> "Document":
        content = path.read_text(encoding="utf-8")
        last_modified = datetime.datetime.fromtimestamp(path.stat().st_mtime)
        return cls(path=path, content=content, last_modified=last_modified)

    def metadata(self) -> dict:
        return {
            "path": str(self.path),
            "last_modified": self.last_modified.isoformat(),
            "length": len(self.content),
        }
