from dataclasses import dataclass
from pathlib import Path
from typing import Optional

@dataclass
class FileData:
    path: Path
    content: bytes


def read_file(path: str) -> FileData:
    p = Path(path)
    content = p.read_bytes()
    return FileData(path=p, content=content)


def write_file(file_data: FileData) -> None:
    file_data.path.write_bytes(file_data.content)
