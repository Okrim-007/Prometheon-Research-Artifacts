from datetime import datetime
from typing import List, Dict, Any
from src.database import get_connection
from src.models import AuditEntry


def create_audit_entry(transaction_id: str, status: str, message: str = None) -> AuditEntry:
    timestamp = datetime.now().isoformat()
    
    conn = get_connection()
    cursor = conn.cursor()
    
    cursor.execute("""
        INSERT INTO audit_entries (transaction_id, timestamp, status, message)
        VALUES (?, ?, ?, ?)
    """, (transaction_id, timestamp, status, message))
    
    conn.commit()
    audit_id = cursor.lastrowid
    
    return AuditEntry(
        audit_id=audit_id,
        transaction_id=transaction_id,
        timestamp=timestamp,
        status=status,
        message=message
    )


def log_transaction_processing(transaction_id: str, is_valid: bool, errors: List[tuple[str, str]] = None):
    if is_valid:
        create_audit_entry(transaction_id, "valid", "Transaction validated successfully")
    else:
        error_summary = "; ".join([f"{field}: {msg}" for field, msg in errors]) if errors else "Validation failed"
        create_audit_entry(transaction_id, "invalid", error_summary)


def get_all_audit_entries() -> List[Dict[str, Any]]:
    conn = get_connection()
    cursor = conn.cursor()
    
    cursor.execute("""
        SELECT audit_id, transaction_id, timestamp, status, message
        FROM audit_entries
        ORDER BY timestamp
    """)
    
    entries = []
    for row in cursor.fetchall():
        entries.append({
            'audit_id': row['audit_id'],
            'transaction_id': row['transaction_id'],
            'timestamp': row['timestamp'],
            'status': row['status'],
            'message': row['message']
        })
    
    return entries
