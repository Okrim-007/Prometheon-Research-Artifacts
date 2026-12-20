from datetime import datetime
from src.entities import TransactionRecord, AuditTrailEntry

def log_audit_entry(transaction: TransactionRecord) -> AuditTrailEntry:
    event = 'VALID' if not transaction.validation_errors else 'INVALID'
    details = None
    if transaction.validation_errors:
        details = '; '.join(transaction.validation_errors)
    entry = AuditTrailEntry(
        transaction_id=transaction.transaction_id,
        event=event,
        timestamp=datetime.utcnow(),
        details=details
    )
    return entry
