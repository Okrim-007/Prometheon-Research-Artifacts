from datetime import datetime
from typing import List
from src.entities import AuditTrailEntry

class AuditTrailLogger:
    def __init__(self):
        self.entries: List[AuditTrailEntry] = []

    def log(self, action: str, details: str) -> None:
        entry = AuditTrailEntry(timestamp=datetime.utcnow(), action=action, details=details)
        self.entries.append(entry)

    def get_entries(self) -> List[AuditTrailEntry]:
        return list(self.entries)
