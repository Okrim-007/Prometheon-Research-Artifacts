from src.models import AuditEntry
from src.database import Database
from src.timestamp_util import get_current_timestamp
from typing import Optional


class AuditLogger:
    """Manages audit trail creation and storage."""

    def __init__(self, db: Database):
        self.db = db

    def create_audit_entry(self, transaction_id: str, action: str, details: Optional[str] = None) -> AuditEntry:
        """Create and store an audit entry."""
        cursor = self.db.conn.cursor()
        timestamp = get_current_timestamp()

        cursor.execute("""
            INSERT INTO audit_entries (transaction_id, action, timestamp, details)
            VALUES (?, ?, ?, ?)
        """, (transaction_id, action, timestamp, details))
        self.db.conn.commit()

        audit_id = cursor.lastrowid

        return AuditEntry(
            audit_id=audit_id,
            transaction_id=transaction_id,
            action=action,
            timestamp=timestamp,
            details=details
        )


def create_audit_entry(db: Database, transaction_id: str, action: str, details: Optional[str] = None) -> AuditEntry:
    """Convenience function to create an audit entry."""
    logger = AuditLogger(db)
    return logger.create_audit_entry(transaction_id, action, details)
