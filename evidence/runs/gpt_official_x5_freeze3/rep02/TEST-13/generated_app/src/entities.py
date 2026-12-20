from dataclasses import dataclass, field
from datetime import datetime
from typing import List, Optional

@dataclass
class TransactionRecord:
    transaction_id: str
    date: datetime
    amount: float
    currency: str
    description: str

@dataclass
class AuditTrailEntry:
    timestamp: datetime
    action: str
    details: str

@dataclass
class ComplianceReport:
    generated_at: datetime
    validation_errors: List[str] = field(default_factory=list)
    audit_entries: List[AuditTrailEntry] = field(default_factory=list)
