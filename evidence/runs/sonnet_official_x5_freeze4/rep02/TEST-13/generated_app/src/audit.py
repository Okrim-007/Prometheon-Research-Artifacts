from src.models import AuditEntry
from datetime import datetime


class AuditLogger:
    def __init__(self):
        pass


def create_audit_entry(operation: str, details: str) -> AuditEntry:
    return AuditEntry(
        entry_id=0,
        timestamp=datetime.now().isoformat(),
        operation=operation,
        details=details
    )
