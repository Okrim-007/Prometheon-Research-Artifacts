from dataclasses import dataclass
from datetime import datetime

@dataclass
class Task:
    id: int
    description: str
    created_at: datetime

    def __post_init__(self):
        if not isinstance(self.id, int):
            raise TypeError("id must be an int")
        if not isinstance(self.description, str):
            raise TypeError("description must be a str")
        if not isinstance(self.created_at, datetime):
            raise TypeError("created_at must be a datetime instance")
        if not self.description.strip():
            raise ValueError("description cannot be empty or whitespace")
