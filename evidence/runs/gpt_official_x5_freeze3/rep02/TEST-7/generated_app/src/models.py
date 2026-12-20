from dataclasses import dataclass
from datetime import datetime


@dataclass
class APIData:
    id: int
    timestamp: datetime
    content: str
