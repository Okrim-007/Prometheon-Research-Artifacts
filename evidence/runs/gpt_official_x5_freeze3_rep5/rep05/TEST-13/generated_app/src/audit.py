from datetime import datetime
from src.entities import AuditTrailEntry, TransactionRecord

def log_audit_entry(transaction: TransactionRecord, event: str, details: str | None = None) -> AuditTrailEntry:
    return AuditTrailEntry(
        transaction_id=transaction.transaction_id,
        event=event,
        timestamp=datetime.utcnow(),
        details=details
    )