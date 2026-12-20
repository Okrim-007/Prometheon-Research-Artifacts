import uuid
from datetime import datetime
from src.entities import AuditTrailEntry

def log_audit_entry(action: str, transaction_id: str | None = None, details: str | None = None) -> AuditTrailEntry:
    return AuditTrailEntry(
        entry_id=str(uuid.uuid4()),
        action=action,
        transaction_id=transaction_id,
        timestamp=datetime.utcnow(),
        details=details
    )
