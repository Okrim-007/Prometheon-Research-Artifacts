from dataclasses import dataclass
from datetime import datetime

@dataclass
class Task:
    id: int
    description: str
    created_at: datetime
