from dataclasses import dataclass
from datetime import datetime
from typing import List

@dataclass(frozen=True)
class AuditTrailEntry:
    timestamp: str
    action: str
    details: str


def log_audit_entry(action: str, details: str) -> AuditTrailEntry:
    timestamp = datetime.utcnow().isoformat() + 'Z'
    return AuditTrailEntry(timestamp=timestamp, action=action, details=details)
