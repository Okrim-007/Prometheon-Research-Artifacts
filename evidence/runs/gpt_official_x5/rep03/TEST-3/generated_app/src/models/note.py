from dataclasses import dataclass
from typing import Optional

@dataclass
class Note:
    id: Optional[int]
    title: str
    content: str
