import time
from datetime import datetime
from dataclasses import dataclass

@dataclass
class AuditEntry:
    timestamp: str
    event_type: str
    record_count: int
    error_count: int
    processing_duration_ms: int
    details: str = None

def create_audit_entry(event_type: str, record_count: int, error_count: int, processing_duration_ms: int, details: str = None) -> AuditEntry:
    timestamp = datetime.utcnow().isoformat() + 'Z'
    return AuditEntry(
        timestamp=timestamp,
        event_type=event_type,
        record_count=record_count,
        error_count=error_count,
        processing_duration_ms=processing_duration_ms,
        details=details
    )
