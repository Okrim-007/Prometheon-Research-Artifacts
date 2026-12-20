from dataclasses import dataclass
from datetime import datetime

@dataclass
class Task:
    id: int | None
    description: str
    created_at: datetime
