from dataclasses import dataclass
from typing import Optional

@dataclass(frozen=True)
class Task:
    id: Optional[int]
    description: str
