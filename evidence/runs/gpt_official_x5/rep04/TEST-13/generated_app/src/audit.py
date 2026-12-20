from datetime import datetime
from src.entities import AuditTrailEntry, TransactionRecord

def log_audit_entry(transaction: TransactionRecord, status: str, message: str | None = None) -> AuditTrailEntry:
    return AuditTrailEntry(
        transaction_id=transaction.transaction_id,
        processed_timestamp=datetime.utcnow(),
        status=status,
        message=message
    )
