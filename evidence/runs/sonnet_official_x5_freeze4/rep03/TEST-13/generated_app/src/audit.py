from src.models import AuditEntry
from src.database import Database
from src.timestamp_util import get_current_timestamp


class AuditLogger:
    def __init__(self, db: Database):
        self.db = db
        
    def log(self, transaction_id: str, action: str, details: str):
        """Create and store an audit entry."""
        entry = create_audit_entry(transaction_id, action, details)
        cursor = self.db.conn.cursor()
        cursor.execute("""
            INSERT INTO audit_entries (transaction_id, action, timestamp, details)
            VALUES (?, ?, ?, ?)
        """, (entry.transaction_id, entry.action, entry.timestamp, entry.details))
        self.db.conn.commit()


def create_audit_entry(transaction_id: str, action: str, details: str) -> AuditEntry:
    """Create an audit entry with current timestamp."""
    return AuditEntry(
        entry_id=None,
        transaction_id=transaction_id,
        action=action,
        timestamp=get_current_timestamp(),
        details=details
    )
