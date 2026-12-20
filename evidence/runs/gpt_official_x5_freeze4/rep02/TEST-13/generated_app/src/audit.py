from datetime import datetime
from src.entities import AuditTrailEntry

def log_audit_entry(action: str, details: str) -> AuditTrailEntry:
    return AuditTrailEntry(timestamp=datetime.utcnow(), action=action, details=details)
