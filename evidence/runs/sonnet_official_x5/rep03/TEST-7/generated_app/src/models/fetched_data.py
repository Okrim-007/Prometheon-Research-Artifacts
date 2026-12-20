from dataclasses import dataclass
from typing import Optional
from datetime import datetime


@dataclass
class FetchedData:
    """Domain model for fetched data records."""
    id: Optional[int]
    timestamp: datetime
    url: str
    status_code: int
    response_body: str
    error_message: Optional[str]
